from django.contrib import admin
from .models import Category, Product, Enquiry

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'model_number', 'is_featured', 'is_available']
    list_filter = ['category', 'is_featured', 'is_available']
    search_fields = ['name', 'model_number']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['is_featured', 'is_available']

@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'product', 'created_at', 'is_read']
    list_filter = ['is_read']
    list_editable = ['is_read']
