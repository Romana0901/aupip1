from flask import Flask
from extensions import db,migrate
from models import Profesor, Uconica

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:@localhost/aup1'

#zadatak 4.1 ruta za dodavanje nove ucionice
#zadatak 4.2 ruta za ispis svih ucionica
#ruta za ispis svih kolegija

db.init_app(app)
migrate.init_app(app,db)
@app.route('/')
def index():
    return "pocetna"

if __name__ == "__main__":
    app.run(debug=True)

app.route('/nova_ucionica/<oznaka>/<kat>/<kapacitet>')
def nova_ucionica(oznaka,kat,kapacitet):
    ucionica = Ucionica(oznaka=oznaka,kat=kat,kapacitet=kapacitet)
    db.session.add(ucionica)
    db.session.commit()
    return "Dodana ucionica"

@app.route("/ucionice")
def ucionice():
    ucionice = Uconica.query.all()
    return jsonify(u.to_dict() for u in ucionice)

def to_dict(self):
    return {
        "id":self.id,
        "oznaka":self.oznaka,
        "kat":self.kat,
        "kapacitet":self.kapacitet,

    }