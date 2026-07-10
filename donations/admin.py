from django.contrib import admin
from .models import Donation


@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ('user', 'campaign', 'amount', 'date', 'anonymous')
    list_filter = ('date', 'anonymous')
    search_fields = ('user__email', 'campaign__title')
    date_hierarchy = 'date'
