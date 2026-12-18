from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

app_name = "contas"

login_view = auth_views.LoginView.as_view(template_name="contas/login.html")
logout_view = auth_views.LogoutView.as_view()

urlpatterns = [
    path("login/", login_view, name="login"),
    path("login", login_view, name="login_sem_barra"),
    path("logout/", logout_view, name="logout"),
    path("logout", logout_view, name="logout_sem_barra"),
    path("cadastro/", views.cadastro, name="cadastro"),
    path("cadastro", views.cadastro, name="cadastro_sem_barra"),
]
