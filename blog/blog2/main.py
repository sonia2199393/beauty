from flask import Flask, render_template, request, redirect, url_for
from db import *

app = Flask(__name__)


@app.route("/")
def index():
    sections = get_blog_sections()
    return render_template("index.html", sections=sections)

@app.route("/<section_slug>")
def section_page(section_slug):
    sections = get_blog_sections()
    section = get_sections_by_slug(section_slug)

    @app.route("/add-post", methods=["GET", "POST"])
    def add_post():
        sections = get_blog_sections()
        return render_template("add_post.html", sections=sections)

    if not section:
        return "Розділ не найдено", 404

    posts = get_section_posts(section["id"])

    return render_template("section.html", sections=sections, section = section, posts=posts)


app.run()
