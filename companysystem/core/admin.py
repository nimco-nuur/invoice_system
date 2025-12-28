
# Register your models here.
from django.contrib import admin
from .models import Customer,Service,Invoice


admin.site.site_header = 'company_system'
admin.site.index_title = 'company_system adminstration'


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
       list_display = (
        'name',
        'phone',)
       search_fields = ('name', 'phone')
    


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'price')
    search_fields = ['name']

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'customer',
        'service',
        'amount_charged',
        'amount_paid',
        'balance',
        'created_at'
    )
    list_editable = ['amount_charged','amount_paid']

    autocomplete_fields = ['customer', 'service']
    list_select_related = ['customer', 'service']





