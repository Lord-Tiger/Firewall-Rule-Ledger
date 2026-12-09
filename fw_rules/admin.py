from django.contrib import admin
from .models import FirewallRequest, AuditLogEntry

admin.site.register(FirewallRequest)

# Register your models here.
@admin.register(AuditLogEntry)
class AuditLogEntryAdmin(admin.ModelAdmin):
    list_display = ('timestamp', 'user', 'action', 'target')
    list_filter = ('user',)
    search_fields = ('user', 'target')

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False