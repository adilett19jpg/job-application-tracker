from extensions import db

class Company(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100))

    industry = db.Column(db.String(100))

    location = db.Column(db.String(100))

    website = db.Column(db.String(100))

    jobs = db.relationship(
        "JobPosition",
        backref="company",
        lazy=True
    )
    
    user_id = db.Column(
    db.Integer,
    db.ForeignKey("user.id")
    )
        
    