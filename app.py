import os
from flask import Flask, render_template, abort
import data

app = Flask(__name__)

PAGES = [
    ("home", "/", "Home"),
    ("about", "/about", "About"),
    ("skills", "/skills", "Skills"),
    ("projects", "/projects", "Projects"),
    ("experience", "/experience", "Experience"),
    ("certifications", "/certifications", "Certifications"),
    ("contact", "/contact", "Contact"),
]


@app.context_processor
def inject_globals():
    return {"profile": data.PROFILE, "pages": PAGES}


def cert_image_exists(name):
    return os.path.exists(os.path.join(app.static_folder, "certificates", name))


@app.route("/")
def home():
    return render_template("home.html", page="home", stats=data.STATS,
                           projects=data.PROJECTS[:3], skills=data.SKILLS)


@app.route("/about")
def about():
    return render_template("about.html", page="about", about=data.ABOUT,
                           education=data.EDUCATION, soft=data.SOFT_SKILLS)


@app.route("/skills")
def skills():
    return render_template("skills.html", page="skills", skills=data.SKILLS, soft=data.SOFT_SKILLS)


@app.route("/projects")
def projects():
    return render_template("projects.html", page="projects", projects=data.PROJECTS)


@app.route("/experience")
def experience():
    return render_template("experience.html", page="experience",
                           experience=data.EXPERIENCE, education=data.EDUCATION)


@app.route("/certifications")
def certifications():
    certs = [dict(c, has_image=cert_image_exists(c["image"])) for c in data.CERTIFICATES]
    return render_template("certifications.html", page="certifications", certs=certs)


@app.route("/contact")
def contact():
    return render_template("contact.html", page="contact")


@app.errorhandler(404)
def not_found(_):
    return render_template("404.html", page=""), 404


if __name__ == "__main__":
    app.run(debug=True, port=int(os.environ.get("PORT", 5000)))
