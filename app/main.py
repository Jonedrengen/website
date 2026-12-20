from datetime import date
from flask import Flask, render_template
from routes import *


app = Flask(__name__)


@app.context_processor
def inject_current_year():
    return {"current_year": date.today().year}


@app.route('/')
def index():
    return render_template("home.html")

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