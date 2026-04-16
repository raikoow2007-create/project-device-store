from django.contrib import admin
from .models import Categories, Product


@admin.register(Categories)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
    search_fields = ['name', 'description']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'quantity']
    list_filter = ['category']
    search_fields = ['name', 'description']
    list_editable = ['price', 'quantity']
    list_per_page = 20
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'category')
        }),
        ('Детали', {
            'fields': ('description', 'price', 'quantity', 'image')
        }),
    )