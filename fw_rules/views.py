#Importing classes and stuff from other files and libraries:
from django.shortcuts import render
from rest_framework import viewsets
from .models import FirewallRequest, AuditLogEntry
from .serializers import FirewallRequestSerializer, AuditLogEntrySerializer
from rest_framework.permissions import IsAuthenticated
from .permissions import NotAuditor, is_auditor, IsAdmin, IsAdminOrAuditor
from django.contrib.auth.views import LoginView
from rest_framework.response import Response
from django.contrib import messages
from django.contrib.auth.mixins import UserPassesTestMixin
from django.http import Http404
from django.shortcuts import redirect
from django.views.generic import TemplateView

# Create your views here.
class HomeView(LoginView):      #This is for the home page I created
    template_name = 'home.html'
    redirect_authenticated_user = False

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        if user.is_superuser:
            context['role'] = 'Admin'
        elif is_auditor(user):
            context['role'] = 'Auditor'
        else:
            context['role'] = 'Requester'
        return context

def log_action(user, action, target, details=''):
    AuditLogEntry.objects.create(user=user.username, action=action, target=target, details=details)
    
def decide(obj, user, decision, comment):   ##Shared review rules. It returns ok, message, http_status etc.
    comment = str(comment or '').strip()
    target = f'request {obj.pk}'

    if obj.status != 'Submitted':
        return False, 'Only submitted requests can be reviewed.', 400
    if obj.requester == user.username:
        log_action(user, 'blocked_self_review', target)
        return False, 'You cannot review your own request.', 403
    if not comment:
        return False, 'A comment is required.', 400

    obj.status = decision
    obj.reviewed_by = user
    obj.review_comment = comment
    obj.save()
    log_action(user, decision.lower(), target, comment)
    return True, 'ok', 200

class FirewallRequestViewSet(viewsets.ModelViewSet):    ##This is referencing the object/class in the serializer file.
    serializer_class = FirewallRequestSerializer

    def get_queryset(self):
        user = self.request.user
        if user.is_superuser or is_auditor(user):
            return FirewallRequest.objects.all()
        return FirewallRequest.objects.filter(requester=user.username)

    def get_permissions(self):
        if self.action in ('approve', 'reject'):
            return [IsAuthenticated(), IsAdmin()]
        if self.action == 'create':
            return [IsAuthenticated(), NotAuditor()]
        return [IsAuthenticated()]

    def _decide(self, request, decision):
        obj = self.get_object()
        ok, message, code = decide(obj, request.user, decision, request.data.get('comment', ''))
        if not ok:
            return Response({'detail': message}, status=code)
        return Response(FirewallRequestSerializer(obj).data)

    def approve(self, request, pk=None):
        return self._decide(request, 'Approved')

    def reject(self, request, pk=None):
        return self._decide(request, 'Rejected')

    def perform_create(self, serializer):
        obj = serializer.save(requester=self.request.user.username)
        log_action(self.request.user, 'submitted', f'request {obj.pk}', obj.title)
       
class ReviewQueueView(UserPassesTestMixin, TemplateView):   ##Requests admin queue page.
    template_name = 'review.html'

    def test_func(self):
        return self.request.user.is_superuser

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['pending'] = (FirewallRequest.objects
                              .filter(status='Submitted')
                              .exclude(requester=self.request.user.username)
                              .order_by('created_at'))
        return context

    def post(self, request, *args, **kwargs):
        pk = request.POST.get('request_id', '')
        if not pk.isdigit():
            raise Http404
        obj = FirewallRequest.objects.filter(pk=int(pk)).first()
        if obj is None:
            raise Http404
        decision = 'Approved' if request.POST.get('decision') == 'approve' else 'Rejected'
        ok, message, _ = decide(obj, request.user, decision, request.POST.get('comment'))
        if ok:
            messages.success(request, f'Request {obj.pk} {decision.lower()}.')
        else:
            messages.error(request, message)
        return redirect('review')

class AuditLogPageView(UserPassesTestMixin, TemplateView):
    template_name = 'logs.html'

    def test_func(self):
        u = self.request.user
        return u.is_authenticated and (u.is_superuser or is_auditor(u))

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user_filter = self.request.GET.get('user', '').strip()
        action_filter = self.request.GET.get('action', '').strip()

        entries = AuditLogEntry.objects.all().order_by('-timestamp')
        if user_filter:
            entries = entries.filter(user=user_filter)
        if action_filter:
            entries = entries.filter(action=action_filter)

        context['entries'] = entries
        context['users'] = AuditLogEntry.objects.order_by().values_list('user', flat=True).distinct()
        context['actions'] = AuditLogEntry.objects.order_by().values_list('action', flat=True).distinct()
        context['user_filter'] = user_filter
        context['action_filter'] = action_filter
        return context
        
class AuditLogViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = AuditLogEntrySerializer
    permission_classes = [IsAdminOrAuditor]

    def get_queryset(self):
        queryset = AuditLogEntry.objects.all().order_by('-timestamp')
        user = self.request.query_params.get('user')
        action = self.request.query_params.get('action')
        if user:
            queryset = queryset.filter(user=user)
        if action:
            queryset = queryset.filter(action=action)
        return queryset