from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render


def cadastro(request):
    if request.user.is_authenticated:
        return redirect("projetos:index")

    form = UserCreationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        usuario = form.save()
        login(request, usuario)
        return redirect("projetos:index")
    return render(request, "contas/signup.html", {"form": form})
