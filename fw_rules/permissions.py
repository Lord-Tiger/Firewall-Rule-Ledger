##I created this file to create permissions, so they only get their own data, such as requesters seeing only their requests etc.
from rest_framework.permissions import BasePermission


def is_auditor(user):
    return user.is_authenticated and user.groups.filter(name='Auditor').exists()


class NotAuditor(BasePermission):   ##Auditors are setup as read-only, so they can't create requests with their auditor accounts.
    def has_permission(self, request, view):
        return not is_auditor(request.user)
        
class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.is_superuser
        
class IsAdminOrAuditor(BasePermission):     ##Added this so only admins and auditor roles can access the logs
    def has_permission(self, request, view):
        user = request.user
        return user.is_authenticated and (user.is_superuser or is_auditor(user))