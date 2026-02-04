from django.contrib import admin
from .models import Transaction, Balance

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('description', 'amount', 'transaction_type', 'date', 'category')
    list_filter = ('transaction_type', 'date', 'category')
    search_fields = ('description', 'category')

@admin.register(Balance)
class BalanceAdmin(admin.ModelAdmin):
    list_display = ('amount', 'last_updated')
    readonly_fields = ('last_updated',)
