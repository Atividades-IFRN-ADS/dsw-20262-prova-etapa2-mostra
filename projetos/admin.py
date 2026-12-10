from django.contrib import admin

from .models import Integrante, Projeto


class IntegranteInline(admin.TabularInline):
    model = Integrante
    extra = 1


@admin.register(Projeto)
class ProjetoAdmin(admin.ModelAdmin):
    list_display = ["titulo", "area", "orientador", "autor"]
    list_filter = ["area"]
    search_fields = ["titulo"]
    inlines = [IntegranteInline]


@admin.register(Integrante)
class IntegranteAdmin(admin.ModelAdmin):
    list_display = ["nome", "matricula", "projeto"]
    search_fields = ["nome", "matricula"]
