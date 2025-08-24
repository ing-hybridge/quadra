import os, uuid
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from .models import db, Puesto, Review
from config import allowed_file

puestos_bp = Blueprint("puestos", __name__)

@puestos_bp.app_template_global()
def static_upload(path):
    return url_for("static", filename=f"uploads/{path}")

@puestos_bp.route("/")
def landing():
    puestos = Puesto.query.order_by(Puesto.created_at.desc()).limit(9).all()
    return render_template("landing.html", puestos=puestos)

@puestos_bp.route("/home")
def home():
    puestos = Puesto.query.order_by(Puesto.created_at.desc()).all()
    return render_template("home.html", puestos=puestos)

@puestos_bp.route("/puestos/new", methods=["GET","POST"])
@login_required
def new_puesto():
    if request.method == "POST":
        nombre = request.form.get("nombre","").strip()
        descripcion = request.form.get("descripcion","").strip()
        lat = request.form.get("lat","").strip()
        lng = request.form.get("lng","").strip()
        photo = request.files.get("foto")

        if not nombre or not lat or not lng:
            flash("Nombre, latitud y longitud son obligatorios", "danger")
            return render_template("puesto_form.html")

        try:
            lat = float(lat); lng = float(lng)
        except:
            flash("Lat/Lng inválidos", "danger")
            return render_template("puesto_form.html")

        foto_path = None
        if photo and allowed_file(photo.filename):
            filename = secure_filename(photo.filename)
            ext = filename.rsplit('.',1)[1].lower()
            safe_name = f"{uuid.uuid4().hex}.{ext}"
            save_dir = current_app.config["UPLOAD_FOLDER"]
            os.makedirs(save_dir, exist_ok=True)
            photo.save(os.path.join(save_dir, safe_name))
            foto_path = safe_name

        p = Puesto(user_id=current_user.id, nombre=nombre, descripcion=descripcion, lat=lat, lng=lng, foto_path=foto_path)
        db.session.add(p)
        db.session.commit()
        flash("Puesto creado", "success")
        return redirect(url_for("puestos.detail_puesto", puesto_id=p.id))
    return render_template("puesto_form.html")

@puestos_bp.route("/puestos/<int:puesto_id>")
def detail_puesto(puesto_id: int):
    p = Puesto.query.get_or_404(puesto_id)
    return render_template("puesto_detail.html", p=p)

@puestos_bp.route("/puestos/<int:puesto_id>/edit", methods=["GET","POST"])
@login_required
def edit_puesto(puesto_id: int):
    p = Puesto.query.get_or_404(puesto_id)
    if p.user_id != current_user.id:
        flash("Solo puedes editar tus propios puestos", "warning")
        return redirect(url_for("puestos.detail_puesto", puesto_id=puesto_id))
    if request.method == "POST":
        p.nombre = request.form.get("nombre", p.nombre).strip()
        p.descripcion = request.form.get("descripcion", p.descripcion).strip()
        try:
            p.lat = float(request.form.get("lat", p.lat))
            p.lng = float(request.form.get("lng", p.lng))
        except:
            flash("Lat/Lng inválidos", "danger")
            return render_template("puesto_form.html", p=p)

        photo = request.files.get("foto")
        if photo and allowed_file(photo.filename):
            filename = secure_filename(photo.filename)
            ext = filename.rsplit('.',1)[1].lower()
            safe_name = f"{uuid.uuid4().hex}.{ext}"
            save_dir = current_app.config["UPLOAD_FOLDER"]
            os.makedirs(save_dir, exist_ok=True)
            photo.save(os.path.join(save_dir, safe_name))
            p.foto_path = safe_name

        db.session.commit()
        flash("Puesto actualizado", "success")
        return redirect(url_for("puestos.detail_puesto", puesto_id=p.id))
    return render_template("puesto_form.html", p=p)

@puestos_bp.route("/puestos/<int:puesto_id>/delete", methods=["POST"])
@login_required
def delete_puesto(puesto_id: int):
    p = Puesto.query.get_or_404(puesto_id)
    if p.user_id != current_user.id:
        flash("Solo puedes eliminar tus propios puestos", "warning")
        return redirect(url_for("puestos.detail_puesto", puesto_id=puesto_id))
    db.session.delete(p)
    db.session.commit()
    flash("Puesto eliminado", "success")
    return redirect(url_for("puestos.home"))

@puestos_bp.route("/puestos/<int:puesto_id>/reviews", methods=["POST"])
@login_required
def add_review(puesto_id: int):
    p = Puesto.query.get_or_404(puesto_id)
    score = request.form.get("score")
    comment = request.form.get("comment","").strip()
    try:
        score = int(score) if score else None
        if score is not None and (score < 1 or score > 5):
            raise ValueError()
    except:
        flash("La calificación debe ser un entero 1-5 (o vacío).", "danger")
        return redirect(url_for("puestos.detail_puesto", puesto_id=puesto_id))

    r = Review(user_id=current_user.id, puesto_id=p.id, score=score, comment=comment)
    db.session.add(r)
    db.session.commit()
    flash("¡Gracias por tu reseña!", "success")
    return redirect(url_for("puestos.detail_puesto", puesto_id=p.id))
