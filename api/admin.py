from django.contrib import admin
from .models import Lead, Project, Invoice, Schedule

@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'company', 'status', 'value')
    search_fields = ('name', 'company', 'status')
    list_filter = ('status',)

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'client_name', 'status', 'progress')
    search_fields = ('name', 'client_name', 'status')
    list_filter = ('status',)

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('id', 'invoice_id', 'client_id', 'status', 'total')
    search_fields = ('invoice_id', 'client_id', 'status')
    list_filter = ('status',)

@admin.register(Schedule)
class ScheduleAdmin(admin.ModelAdmin):
    list_display = ('id', 'type', 'frequency', 'email', 'last_sent')
    search_fields = ('type', 'email')
    list_filter = ('type', 'frequency')
