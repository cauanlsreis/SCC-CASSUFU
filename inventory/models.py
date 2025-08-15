from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name='Nome')
    is_active = models.BooleanField(default=True, verbose_name='Ativo')
    description = models.TextField(
        null=True, blank=True, verbose_name='Descrição')
    created_at = models.DateTimeField(
        auto_now_add=True, verbose_name='Criado em')
    updated_at = models.DateTimeField(
        auto_now=True, verbose_name='Atualizado em')

    class Meta:
        ordering = ['name']
        verbose_name = 'Categoria'

    def __str__(self):
        return self.name


class Inventory(models.Model):
    title = models.CharField(max_length=100, verbose_name='Título')
    category = models.ForeignKey(Category, on_delete=models.PROTECT,
                                 related_name='inventory', verbose_name='Categoria')
    unidade = models.IntegerField(default=1, verbose_name='Unidades')
    description = models.TextField(
        null=True, blank=True, verbose_name='Descrição')
    created_at = models.DateTimeField(
        auto_now_add=True, verbose_name='Criado em')
    updated_at = models.DateTimeField(
        auto_now=True, verbose_name='Atualizado em')

    class Meta:
        ordering = ['title']
        verbose_name = 'Produto'

    def __str__(self):
        return self.title
