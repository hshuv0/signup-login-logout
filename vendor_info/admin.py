from django.contrib import admin

from vendor_info.models import Vendor

# Register your models here.

@admin.register(Vendor)

class VendorAdmin(admin.ModelAdmin):
    list_display=('name', 'shop_type', 'contact', 'image')
    search_fields=('name', 'shop_type')