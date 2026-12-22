from datetime import date
import json
from pathlib import Path
from flask import Flask, render_template
from routes import *

# global paths
app = Flask(__name__)
DATA_DIR = Path(__file__).resolve().parent / "data"
STATIC_DIR = Path(__file__).resolve().parent / "static"
TEMPLATES_DIR = Path(__file__).resolve().parent / "templates"

#### Helpers ####
def load_json(filename):
    path = DATA_DIR / filename
    with open(path, encoding="utf-8") as file:
        return json.load(file)

@app.context_processor
def inject_current_year():
    return {"current_year": date.today().year}


##### Routes ######
@app.route('/')
def index():
    hero = load_json("home_card.json")
    return render_template("home.html", hero=hero)

@app.route('/projects/')
def projects():
    return render_template("projects.html")

@app.route('/about/')
def about():
    return render_template("about.html")

@app.route('/contact/')
def contact():
    return render_template("contact.html")


def main():
    app.run(debug=True, port=5001)

if __name__ == "__main__":
    main()