from django.contrib import admin
from django.http import HttpResponse
from openpyxl import Workbook
from .models import Category, Inventory
from django.utils.timezone import is_aware

# Register your models here.


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_active', 'description',
                    'created_at', 'updated_at')
    search_fields = ('name',)
    list_filter = ('is_active',)


@admin.register(Inventory)
class InventoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'unidade',
                    'created_at', 'updated_at')
    search_fields = ('title', 'category__name')
    list_filter = ('category',)

    def export_to_excel(self, request, queryset):
        wb = Workbook()
        ws = wb.active
        ws.title = "Estoque"
        ws.append(['Título', 'Categoria', 'Descrição',
                  'Unidades', 'Criado em', 'Atualizado em'])
        for inventory in queryset:
            ws.append([
                inventory.title,
                inventory.category.name,
                inventory.description,
                getattr(inventory, 'unidade', ''),
                to_naive(inventory.created_at),
                to_naive(inventory.updated_at)
            ])
        response = HttpResponse(
            content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
        response['Content-Disposition'] = 'attachment; filename="inventory.xlsx"'
        wb.save(response)
        return response

    export_to_excel.short_description = 'Exportar para Excel'
    actions = [export_to_excel]


def to_naive(dt):
    if dt and is_aware(dt):
        return dt.replace(tzinfo=None)
    return dt
