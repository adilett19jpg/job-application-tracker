from flask_wtf import FlaskForm
from wtforms import StringField,IntegerField, SelectField, SubmitField
from wtforms.validators import DataRequired, Length, NumberRange


class JobForm(FlaskForm):

    title = StringField(
        "Job Title",
        validators=[
            DataRequired(),
            Length(min=2, max=100)
        ]
    )

    salary = IntegerField(
        "Salary",
        validators=[
            DataRequired(),
            NumberRange(min=0)
        ]
    )

    employment_type = SelectField(
        "Employment Type",
        choices=[
            ("Full-time", "正社員"),
            ("Part-time", "アルバイト"),
            ("Internship", "インターンシップ"),
            ("Contract", "コントラクト")
        ]
    )

    status = SelectField(
        "Status",
        choices=[
            ("Applied", "Applied"),
            ("Interview", "Interview"),
            ("Offer", "Offer"),
            ("Rejected", "Rejected"),
            ("Accepted", "Accepted")
        ]
    )
    
    company_id = SelectField(
        "Company",
        coerce=int
    )

    submit = SubmitField("Save")  
    
    