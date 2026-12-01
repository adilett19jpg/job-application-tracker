from flask import Flask, render_template, redirect, url_for, flash
from forms.company_form import CompanyForm
from models.company import Company
from extensions import db
from flask import redirect
from forms.job_form import JobForm
from models.job import JobPosition
from flask import request
from forms.register_form import RegisterForm
from forms.login_form import LoginForm
from models.user import User
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash



app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///job_tracker.db"
app.config["SECRET_KEY"] = "123456"

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"

db.init_app(app)

with app.app_context():
    db.create_all()



@app.route("/")
def home():

    total_users = User.query.count()
    total_companies = Company.query.count()
    total_jobs = JobPosition.query.count()

    return render_template(
        "home.html",
        total_users=total_users,
        total_companies=total_companies,
        total_jobs=total_jobs
    )

@app.route("/companies/create", methods=["GET", "POST"])
def create_company():

    form = CompanyForm()

    if form.validate_on_submit():

        company = Company(
            name=form.name.data,
            industry=form.industry.data,
            location=form.location.data,
            website=form.website.data,
            user_id=current_user.id
            )


        db.session.add(company)
        db.session.commit()
        
        flash("Company created succesfully.")

        return redirect("/companies")

    return render_template(
        "companies/create.html",
        form=form
    )
    
@app.route("/companies")
@login_required
def company_list():

    companies = Company.query.filter_by(
    user_id=current_user.id
).all()
    
    return render_template(
        "companies/list.html",
        companies=companies
        
    )
    
@app.route("/companies/<int:id>")
def company_detail(id):

    company = Company.query.get_or_404(id)

    return render_template(
        "companies/detail.html",
        company=company
    )

@app.route("/companies/edit/<int:id>", methods=["GET", "POST"])
def edit_company(id):
    
    company = Company.query.get_or_404(id)
    form = CompanyForm(obj=company)
    if form.validate_on_submit():
        
        company.name = form.name.data
        company.industry = form.industry.data
        company.location = form.location.data
        company.website = form.website.data
        
        db.session.commit()

        return redirect("/companies")

    return render_template("companies/edit.html",
        form=form
    )
    
@app.route("/companies/delete/<int:id>")
def delete_company(id):

    company = Company.query.get_or_404(id)

    db.session.delete(company)
    db.session.commit()
    
    flash("Company deleted succesfully.")

    return redirect("/companies")

@app.route("/jobs/create", methods=["GET", "POST"])
@login_required
def create_job():

    form = JobForm()
    companies = Company.query.all()

    form.company_id.choices = [
    (company.id, company.name)
    for company in companies
]

    if form.validate_on_submit():

        job = JobPosition(
        title=form.title.data,
        salary=form.salary.data,
        employment_type=form.employment_type.data,
        status=form.status.data,
        company_id=form.company_id.data,
        user_id=current_user.id)

        

        db.session.add(job)
        db.session.commit()

        flash("Job created successfully.")
        
        return redirect(url_for("list_jobs"))

    return render_template(
        "job/create.html",
        form=form
        
    )
    
@app.route("/jobs/edit/<int:id>", methods=["GET", "POST"])
@login_required
def edit_job(id):

    job = JobPosition.query.get_or_404(id)

    form = JobForm(obj=job)

    if form.validate_on_submit():

        job.title = form.title.data
        job.salary = form.salary.data
        job.employment_type = form.employment_type.data
        job.status = form.status.data
        job.company_id = form.company_id.data
        
        db.session.add(job)
        db.session.commit()

        return redirect(url_for("list_jobs"))

    return render_template(
        "job/edit.html",
        form=form,
        job=job
    )

@app.route("/jobs")
@login_required
def list_jobs():

    search = request.args.get("search", "")

    status = request.args.get("status", "")

    jobs = JobPosition.query

    if search:
        jobs = jobs.filter(
            JobPosition.title.contains(search)
        )

    if status:
        jobs = jobs.filter_by(
            status=status
        )

    jobs = jobs.all()

    return render_template(
        "job/list.html",
        jobs=jobs,
        search=search,
        status=status
    )
    
@app.route("/jobs/delete/<int:id>")
@login_required
def delete_job(id):

    job = JobPosition.query.filter_by(
    user_id=current_user.id
)


    db.session.delete(job)
    db.session.commit()
    
    flash("Job Deleted successfully.")

    return redirect(url_for("list_jobs"))
    
    
@app.route("/dashboard")
@login_required
def dashboard():

    total_jobs = JobPosition.query.count()

    applied_count = JobPosition.query.filter_by(
        status="Applied"
    ).count()

    interview_count = JobPosition.query.filter_by(
        status="Interview"
    ).count()

    offer_count = JobPosition.query.filter_by(
        status="Offer"
    ).count()

    accepted_count = JobPosition.query.filter_by(
        status="Accepted"
    ).count()

    rejected_count = JobPosition.query.filter_by(
        status="Rejected"
    ).count()

    return render_template(
        "dashboard.html",
        total_jobs=total_jobs,
        applied_count=applied_count,
        interview_count=interview_count,
        offer_count=offer_count,
        accepted_count=accepted_count,
        rejected_count=rejected_count
    )
    
@app.route("/register", methods=["GET", "POST"])
def register():

    form = RegisterForm()
    if form.validate_on_submit():

        hashed_password = generate_password_hash(form.password.data)

        user = User(
            username=form.username.data,
            email=form.email.data,
            password=hashed_password
        )

        db.session.add(user)
        db.session.commit()

        return redirect("/")

    return render_template(
        "auth/register.html",
        form=form
    )
    
@login_manager.user_loader
def load_user(user_id):

    return User.query.get(int(user_id))

@app.route("/login", methods=["GET", "POST"])
def login():

    form = LoginForm()

    if form.validate_on_submit():

        user = User.query.filter_by(
            email=form.email.data
        ).first()

        if user and check_password_hash(user.password,form.password.data
):

            login_user(user)

            return redirect("/")

    return render_template(
        "auth/login.html",
        form=form
    )
        
@app.route("/logout")
def logout():

    logout_user()

    return redirect("/")

with app.app_context():
    db.create_all()

@app.route("/users")
@login_required
def user_list():

    users = User.query.all()

    return render_template(
        "user/list.html",
        users=users
    )
    
@app.route("/users/delete/<int:id>")
@login_required
def delete_user(id):

    user = User.query.get_or_404(id)

    db.session.delete(user)
    db.session.commit()

    return redirect("/users")

@app.template_filter("yen")
def yen_filter(value):
    return f"¥{value:,}"


if __name__ == "__main__":
    app.run(debug=True)