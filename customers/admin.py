from django.contrib import admin
from .models import Customer

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name', 'mobile_number', 'operator', 'plan')
    search_fields = ('name', 'mobile_number', 'operator')
