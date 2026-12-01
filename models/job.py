from extensions import db

class JobPosition(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(100))

    salary = db.Column(db.Integer)

    employment_type = db.Column(db.String(50))

    status = db.Column(
        db.String(50),
        default="Applied"
    )

    company_id = db.Column(
        db.Integer,
        db.ForeignKey("company.id")
    )
    
    user_id = db.Column(
    db.Integer,
    db.ForeignKey("user.id")
)
    
    
    