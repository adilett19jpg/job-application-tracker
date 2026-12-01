from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired, Length


class CompanyForm(FlaskForm):

    name = StringField(
        "Company Name",
        validators=[DataRequired()]
    )

    industry = StringField(
        "Industry",
        validators=[
            DataRequired(),
            Length(min=2, max=100)
        ]
    )

    location = StringField("Location")

    website = StringField("Website")

    submit = SubmitField("Save")