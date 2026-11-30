from main import app
from flask_frozen import Freezer

# links like "static/style.css" instead of "/static/style.css",
# so the site works both on a custom domain and on username.github.io/website/
app.config["FREEZER_RELATIVE_URLS"] = True

freezer = Freezer(app)

if __name__ == "__main__":
    freezer.freeze()