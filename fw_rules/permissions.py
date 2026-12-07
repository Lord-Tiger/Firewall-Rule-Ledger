##I created this file to create permissions, so they only get their own data, such as requesters seeing only their requests etc.
from rest_framework.permissions import BasePermission


def is_auditor(user):
    return user.is_authenticated and user.groups.filter(name='Auditor').exists()


class NotAuditor(BasePermission):
    """Auditors are read-only, so they can't create requests."""
    def has_permission(self, request, view):
        return not is_auditor(request.user)