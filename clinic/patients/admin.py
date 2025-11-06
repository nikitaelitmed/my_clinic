from django.contrib import admin
from .models import Patient


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('id', 'last_name', 'first_name', 'birth_date', 'gender', 'phone', 'created_at')
    list_filter = ('gender', 'created_at')
    search_fields = ('last_name', 'first_name', 'phone')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')

    fieldsets = (
        ("Основная информация", {
            'fields': ('last_name', 'first_name', 'middle_name', 'birth_date', 'gender')
        }),
        ("Контакты", {
            'fields': ('phone', 'email', 'address')
        }),
        ("Служебная информация", {
            'fields': ('created_at', 'updated_at')
        }),
    )
