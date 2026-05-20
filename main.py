from flask import Flask, render_template

from database.database import db
from routes.student_routes import student_bp

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///students.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

# REGISTRAR RUTAS
app.register_blueprint(student_bp)


with app.app_context():
    db.create_all()


@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)