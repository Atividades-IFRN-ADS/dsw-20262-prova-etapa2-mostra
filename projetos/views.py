from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db import transaction
from django.http import HttpResponseRedirect
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import IntegranteFormSet, ProjetoForm
from .models import Projeto


def _recent_ids(request, current=None):
    values = request.session.get("projetos_recentes", [])
    ids = [int(value) for value in values if str(value).isdigit()]
    if current is not None:
        ids = [project_id for project_id in ids if project_id != current]
    return ids[:5]


class ProjetoListView(ListView):
    model = Projeto
    template_name = "projetos/index.html"
    context_object_name = "projetos"

    def get_queryset(self):
        return Projeto.objects.prefetch_related("integrantes")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        ids = _recent_ids(self.request)
        recent_projects = Projeto.objects.filter(pk__in=ids)
        by_id = {project.pk: project for project in recent_projects}
        context["recentes"] = [
            by_id[project_id] for project_id in ids if project_id in by_id
        ]
        return context


class ProjetoDetailView(DetailView):
    model = Projeto
    template_name = "projetos/projeto_detail.html"
    context_object_name = "projeto"

    def get_queryset(self):
        return Projeto.objects.prefetch_related("integrantes")

    def get(self, request, *args, **kwargs):
        response = super().get(request, *args, **kwargs)
        request.session["projetos_recentes"] = [
            self.object.pk,
            *_recent_ids(request, self.object.pk),
        ][:5]
        return response


class ProjetoFormMixin:
    form_class = ProjetoForm
    template_name = "projetos/projeto_form.html"

    def get_formset(self):
        return IntegranteFormSet(
            self.request.POST or None,
            instance=getattr(self, "object", None),
            prefix="form",
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.setdefault("formset", self.get_formset())
        return context

    def form_valid(self, form):
        formset = self.get_formset()
        if not formset.is_valid():
            return self.render_to_response(
                self.get_context_data(form=form, formset=formset)
            )

        with transaction.atomic():
            self.object = form.save(commit=False)
            if not self.object.autor_id:
                self.object.autor = self.request.user
            self.object.save()
            formset.instance = self.object
            formset.save()
        return HttpResponseRedirect(self.get_success_url())

    def get_success_url(self):
        return reverse("projetos:detalhe", kwargs={"pk": self.object.pk})


class ProjetoCreateView(LoginRequiredMixin, ProjetoFormMixin, CreateView):
    model = Projeto
    login_url = reverse_lazy("contas:login")


class DonoDoProjetoMixin(LoginRequiredMixin, UserPassesTestMixin):
    login_url = reverse_lazy("contas:login")

    def test_func(self):
        project = self.get_object()
        return project.autor_id == self.request.user.pk


class ProjetoUpdateView(DonoDoProjetoMixin, ProjetoFormMixin, UpdateView):
    model = Projeto


class ProjetoDeleteView(DonoDoProjetoMixin, DeleteView):
    model = Projeto
    template_name = "projetos/projeto_confirm_delete.html"
    success_url = reverse_lazy("projetos:index")


def index(request):
    return ProjetoListView.as_view()(request)


def detalhe(request, pk):
    return ProjetoDetailView.as_view()(request, pk=pk)
