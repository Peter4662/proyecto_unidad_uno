function validarRegistro() {
    var username = document.getElementById("username").value.trim();
    var email = document.getElementById("email").value.trim();
    var password = document.getElementById("password").value.trim();
    var confirmPassword = document.getElementById("confirm_password").value.trim();

    if (username == null || username.length < 3 || username.length > 50) {
        alert("El usuario debe tener entre 3 y 50 caracteres");
        document.getElementById("username").style.background = '#a1b7f2ff';
        document.getElementById("username").focus();
        return false;
    } else {
        document.getElementById("username").style.background = '';
    }

    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)|| email == null || email.length == 0) {
        alert("Debes ingresar un correo válido");
        document.getElementById("email").style.background = '#a1b7f2ff';
        document.getElementById("email").focus();
        return false;
    } else {
        document.getElementById("email").style.background = '';
    }

    if (password.length < 6 || password == null || password.length == 0) {
        alert("La contraseña debe tener al menos 6 caracteres");
        document.getElementById("password").style.background = '#a1b7f2ff';
        document.getElementById("password").focus();
        return false;
    } else {
        document.getElementById("password").style.background = '';
    }

    if (password !== confirmPassword || confirmPassword == null || confirmPassword.length == 0) {
        alert("Las contraseñas no coinciden");
        document.getElementById("confirm_password").style.background = '#a1b7f2ff';
        document.getElementById("confirm_password").focus();
        return false;
    } else {
        document.getElementById("confirm_password").style.background = '';
    }

    return true;
}

function validarInicioSesion() {
    var email = document.getElementById("email").value.trim();
    var password = document.getElementById("password").value.trim();

    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)|| email == null || email.length == 0) {
        alert("Debes ingresar el correo electronico");
        document.getElementById("email").style.background = '#a1b7f2ff';
        document.getElementById("email").focus();
        return false;
    } else {
        document.getElementById("email").style.background = '';
    }

    if (password.length < 6 || password == null || password.length == 0) {
        alert("Ingresa la contraseña correspondiente");
        document.getElementById("password").style.background = '#a1b7f2ff';
        document.getElementById("password").focus();
        return false;
    } else {
        document.getElementById("password").style.background = '';
    }

    return true;
}

function validarEdicion() {
    var username = document.getElementById("username").value.trim();
    var email = document.getElementById("email").value.trim();

    if (username == null || username.length < 3 || username.length > 50) {
        alert("El usuario debe tener entre 3 y 50 caracteres");
        document.getElementById("username").style.background = '#a1b7f2ff';
        document.getElementById("username").focus();
        return false;
    } else {
        document.getElementById("username").style.background = '';
    }

    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)|| email == null || email.length == 0) {
        alert("Debes ingresar un correo electronico valido");
        document.getElementById("email").style.background = '#a1b7f2ff';
        document.getElementById("email").focus();
        return false;
    } else {
        document.getElementById("email").style.background = '';
    }

    return true;
}

function editar() {
    if (confirm("¿Estás seguro de editar este usuario?") == true) {
        return true;
    } else {
        return false;
    }
}
