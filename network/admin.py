from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from .models import NetworkNode, Product

@admin.action(description='Очистить задолженность перед поставщиком у выбранных узлов')
def clear_debt(modeladmin, request, queryset):
    queryset.update(debt_to_supplier=0)

@admin.register(NetworkNode)
class NetworkNodeAdmin(admin.ModelAdmin):
    list_display = (
        'name', 'email', 'country', 'city', 'street', 'building',
        'supplier_link', 'debt_to_supplier', 'level_display', 'created_at',
    )
    list_filter = ('city',)  # фильтр по названию города (требование задания)
    search_fields = ('name', 'email', 'city', 'country')
    actions = [clear_debt]

    fieldsets = (
        ('Общее', {'fields': ('name', 'email', 'country', 'city', 'street', 'building')}),
        ('Иерархия', {'fields': ('supplier',)}),
        ('Финансы', {'fields': ('debt_to_supplier',)}),
        ('Служебное', {'fields': ('created_at',)}),
    )
    readonly_fields = ('created_at',)

    def supplier_link(self, obj):
        if not obj.supplier:
            return '—'
        url = reverse('admin:network_networknode_change', args=[obj.supplier.id])
        return format_html('<a href="{}">{}</a>', url, obj.supplier.name)
    supplier_link.short_description = 'Поставщик'

    def level_display(self, obj):
        return obj.level
    level_display.short_description = 'Уровень'

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'model', 'node', 'market_release_date')
    list_filter = ('node__country', 'node__city', 'market_release_date')
    search_fields = ('title', 'model', 'node__name')

