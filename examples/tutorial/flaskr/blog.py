from flask import Blueprint
from flask import flash
from flask import g
from flask import redirect
from flask import render_template
from flask import request
from flask import url_for
from werkzeug.exceptions import abort

from .auth import login_required

from .models import Post
from .models import db

import os

from flask import current_app
from werkzeug.utils import secure_filename

bp = Blueprint("blog", __name__)


@bp.route("/")
@bp.route("/")
def index():
    posts = Post.query.order_by(
        Post.created.desc()
    ).all()

    return render_template(
        "blog/index.html",
        posts=posts
    )

def get_post(id, check_author=True):
    post = Post.query.get(id)

    if post is None:
        abort(404, f"Post id {id} doesn't exist.")

    if check_author and post.author_id != g.user.id:
        abort(403)

    return post


@bp.route("/create", methods=("GET", "POST"))
@login_required
def create():
    """Create a new post for the current user."""
    if request.method == "POST":
        title = request.form["title"]
        body = request.form["body"]
        imagem = request.files["imagem_post"]
        filename = None
        error = None

        if not title:
            error = "Title is required."

        if error is not None:
            flash(error)

        else:
            
            if imagem and imagem.filename:
                filename = secure_filename(imagem.filename)

                imagem.save(
                    os.path.join(
                        current_app.static_folder,
                        "uploads",
                        filename
                    )
                )

            novo_post = Post(
                title=title,
                body=body,
                author_id=g.user.id,
                imagem_post=filename
            )

            db.session.add(novo_post)
            db.session.commit()
            return redirect(url_for("blog.index"))

    return render_template("blog/create.html")


@bp.route("/<int:id>/update", methods=("GET", "POST"))
@login_required
def update(id):
    """Update a post if the current user is the author."""
    post = get_post(id)

    if request.method == "POST":
        title = request.form["title"]
        body = request.form["body"]
        imagem = request.files["imagem_post"]
        filename = None
        error = None

        if not title:
            error = "Title is required."

        if error is not None:
            flash(error)
        else:
            if imagem and imagem.filename:
                filename = secure_filename(imagem.filename)

                imagem.save(
                    os.path.join(
                        current_app.static_folder,
                        "uploads",
                        filename
                    )
                )

                post.imagem_post = filename
            post.title = title
            post.body = body

            db.session.commit()
            
            return redirect(url_for("blog.index"))

    return render_template("blog/update.html", post=post)


@bp.route("/<int:id>/delete", methods=("POST",))
@login_required
def delete(id):
    post = get_post(id)

    db.session.delete(post)
    db.session.commit()

    return redirect(url_for("blog.index"))
