from django.shortcuts import get_object_or_404, render

from .models import Projeto


def index(request):
    projetos = Projeto.objects.all()
    return render(request, "projetos/index.html", {"projetos": projetos})


def detalhe(request, pk):
    projeto = get_object_or_404(Projeto, pk=pk)
    return render(request, "projetos/projeto_detail.html", {"projeto": projeto})
