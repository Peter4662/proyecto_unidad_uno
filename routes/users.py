from flask import Blueprint, render_template, redirect, url_for, flash, request, session
from extensions import db
from models.user import User
from forms.user_forms import RegisterForm, LoginForm, EditProfileForm, DeleteUserForm
import email_validator

users_bp = Blueprint('users', __name__)

# Decorador login_required
def login_required(f):
    from functools import wraps
    def wrap(*args, **kwargs):
        if 'user_id' not in session:
            flash('Debes iniciar sesión primero', 'warning')
            return redirect(url_for('users.login'))
        return f(*args, **kwargs)
    return wraps(f)(wrap)

# Registro
@users_bp.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        if User.query.filter_by(email=form.email.data).first():
            flash('El email ya está registrado', 'danger')
            return redirect(url_for('users.register'))

        user = User(username=form.username.data, email=form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash('Registro exitoso, ahora puedes iniciar sesión', 'success')
        return redirect(url_for('users.login'))

    return render_template('register.html', form=form)

# Login
@users_bp.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and user.check_password(form.password.data):
            session['user_id'] = user.id
            session['username'] = user.username
            flash('Has iniciado sesión correctamente', 'success')
            return redirect(url_for('users.profile', id=user.id))
        else:
            flash('Credenciales incorrectas', 'danger')

    return render_template('login.html', form=form)

# Logout
@users_bp.route('/logout')
def logout():
    session.clear()
    flash('Sesión cerrada correctamente', 'info')
    return redirect(url_for('users.login'))

# Perfil
@users_bp.route('/profile/<int:id>')
@login_required
def profile(id):
    user = User.query.get_or_404(id)
    return render_template('profile.html', user=user)

# Editar perfil
@users_bp.route("/users/<int:id>/edit", methods=["GET", "POST"])
@login_required
def edit_profile(id):
    user = User.query.get_or_404(id)
    form = EditProfileForm(obj=user)

    if form.validate_on_submit():
        user.username = form.username.data
        user.email = form.email.data

        if form.password.data:  
            user.set_password(form.password.data)  # asumiendo que tienes este método

        db.session.commit()
        flash("Perfil actualizado correctamente", "success")
        return redirect(url_for("users.user_list"))

    return render_template("edit_profile.html", form=form, user=user)

# Eliminar perfil
@users_bp.route('/profile/<int:id>/delete', methods=['POST'])
@login_required
def delete_profile(id):
    user = User.query.get_or_404(id)
    db.session.delete(user)
    db.session.commit()
    flash('Usuario eliminado', 'info')
    return redirect(url_for('home'))

@users_bp.route('/users', methods=['GET'])
@login_required
def user_list():
    users = User.query.all()
    delete_form = DeleteUserForm()
    return render_template("user_list.html", users=users, delete_form=delete_form)