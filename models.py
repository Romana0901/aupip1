from extensions import db
class Profesor(db.Model):
    __tablename__ = 'profesori'
    id = db.Column(db.Integer, primary_key=True)
    ime=db.Column(db.String(50), nullable=False)
    prezime=db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    titula=db.Column(db.String(20), nullable=False)


class Kolegij(db.Model):
    __tablename__ = "kolegiji"

    id = db.Column(db.Integer, primary_key=True)
    naziv = db.Column(db.String(60), nullable=False)
    ects = db.Column(db.Integer, nullable=False)
    semestar = db.Column(db.Integer, nullable=True)

    nositelj_id = db.Column(db.Integer, db.ForeignKey("profesori.id"), nullable=True)


class Uconica(db.Model):
    __tablename__ = 'uconice'
    id = db.Column(db.Integer, primary_key=True)
    oznaka = db.Column(db.String(50), nullable=False)
    kat = db.Column(db.Integer, nullable=False)
    kapacitet = db.Column(db.Integer, nullable=False)

class TerminNastave(db.Model):
    __tablename__ = "termini_nastave"
    id = db.Column(db.Integer, primary_key=True)
    dan_u_tjednu = db.Column(db.String(20), nullable=False)
    vrijeme_pocetka=db.Column(db.String(20), nullable=False)
    trajanje = db.Column(db.String(20), nullable=False)

    profesor_id = db.Column(db.Integer, db.ForeignKey("profesori.id"), nullable=False)
    kolegij_id = db.Column(db.Integer, db.ForeignKey("kolegiji.id"), nullable=False)
    profesor  = db.relationship("Profesor",back_populates="termini")
    kolegij = db.relationship("Kolegij",back_populates="profesor")


