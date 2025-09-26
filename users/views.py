from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import UserRegistrationForm, UserLoginForm
from .forms import UserEditForm
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
import logging
logger = logging.getLogger(__name__)


def register_view(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, '¡Registro exitoso!')
            return redirect('home')
        else:
            messages.error(request, 'Por favor corrige los errores en el formulario.')
            logger.warning('Registro fallido: %s', form.errors.as_json())
    else:
        form = UserRegistrationForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            # AuthenticationForm already validated credentials; get the user
            user = form.get_user()
            if user is not None:
                login(request, user)
                messages.success(request, '¡Inicio de sesión exitoso!')
                logger.info('User %s logged in successfully', user.username)
                next_url = request.POST.get('next') or request.GET.get('next', 'home')
                return redirect(next_url)
        else:
            # Log form errors for debugging
            logger.warning('Login fallido: %s', form.errors.as_json())
            messages.error(request, 'Usuario o contraseña incorrectos.')
    else:
        form = UserLoginForm(request)
    return render(request, 'login.html', {'form': form})

@login_required
def profile_view(request):
    return render(request, 'profile.html')


@login_required
def profile_edit(request):
    user = request.user
    if request.method == 'POST':
        edit_form = UserEditForm(request.POST, instance=user)
        pwd_form = PasswordChangeForm(user, request.POST)
        if 'save_profile' in request.POST and edit_form.is_valid():
            edit_form.save()
            messages.success(request, 'Perfil actualizado correctamente.')
            return redirect('users:profile')
        if 'change_password' in request.POST and pwd_form.is_valid():
            user = pwd_form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Contraseña actualizada correctamente.')
            return redirect('users:profile')
        # fallthrough: show errors below
    else:
        edit_form = UserEditForm(instance=user)
        pwd_form = PasswordChangeForm(user)

    return render(request, 'users/profile_edit.html', {
        'edit_form': edit_form,
        'pwd_form': pwd_form,
    })
