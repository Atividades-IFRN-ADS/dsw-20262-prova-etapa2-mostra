from django.urls import path

from . import views

app_name = "projetos"

urlpatterns = [
    path("", views.ProjetoListView.as_view(), name="index"),
    path("novo/", views.ProjetoCreateView.as_view(), name="criar"),
    path("<int:pk>/editar/", views.ProjetoUpdateView.as_view(), name="editar"),
    path("<int:pk>/excluir/", views.ProjetoDeleteView.as_view(), name="excluir"),
    path("<int:pk>/", views.ProjetoDetailView.as_view(), name="detalhe"),
]
