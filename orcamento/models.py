from django.db import models


class ProjetoSteelFrame(models.Model):
    titulo = models.CharField(max_length=200, verbose_name="Nome do projeto")
    descricao = models.TextField(verbose_name="Descrição")
    localizacao = models.CharField(max_length=200, blank=True, verbose_name="Localização")
    data_projeto = models.DateField(blank=True, null=True, verbose_name="Data da obra")
    imagem_capa = models.ImageField(
        upload_to="steel_frame/capas/",
        verbose_name="Foto de capa"
    )
    publicado = models.BooleanField(default=True, verbose_name="Publicado")
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Projeto Steel Frame"
        verbose_name_plural = "Projetos Steel Frame"
        ordering = ["-criado_em"]

    def __str__(self):
        return self.titulo


class FotoProjeto(models.Model):
    projeto = models.ForeignKey(
        ProjetoSteelFrame,
        on_delete=models.CASCADE,
        related_name="fotos",
        verbose_name="Projeto"
    )
    imagem = models.ImageField(
        upload_to="steel_frame/galeria/",
        verbose_name="Imagem"
    )
    legenda = models.CharField(max_length=200, blank=True, verbose_name="Legenda")
    ordem = models.PositiveIntegerField(default=0, verbose_name="Ordem")

    class Meta:
        verbose_name = "Foto do projeto"
        verbose_name_plural = "Fotos dos projetos"
        ordering = ["ordem"]

    def __str__(self):
        return f"Foto - {self.projeto.titulo}"
