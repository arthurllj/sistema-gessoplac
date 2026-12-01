from django.contrib import admin
from .models import ProjetoSteelFrame, FotoProjeto


class FotoProjetoInline(admin.TabularInline):
    model = FotoProjeto
    extra = 1


@admin.register(ProjetoSteelFrame)
class ProjetoSteelFrameAdmin(admin.ModelAdmin):
    list_display = ("titulo", "localizacao", "data_projeto", "publicado")
    list_filter = ("publicado", "data_projeto")
    search_fields = ("titulo", "descricao", "localizacao")
    list_editable = ("publicado",)
    inlines = [FotoProjetoInline]


@admin.register(FotoProjeto)
class FotoProjetoAdmin(admin.ModelAdmin):
    list_display = ("projeto", "legenda", "ordem")
    list_filter = ("projeto",)
