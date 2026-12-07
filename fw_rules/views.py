from django.shortcuts import render
from rest_framework import viewsets
from .models import FirewallRequest
from .serializers import FirewallRequestSerializer
from rest_framework.permissions import IsAuthenticated
from .permissions import NotAuditor, is_auditor
from django.contrib.auth.views import LoginView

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

class FirewallRequestViewSet(viewsets.ModelViewSet):    #This is referencing the object/class in the serializer file.
    serializer_class = FirewallRequestSerializer

    def get_queryset(self):
        user = self.request.user
        if user.is_superuser or is_auditor(user):
            return FirewallRequest.objects.all()
        return FirewallRequest.objects.filter(requester=user.username)

    def get_permissions(self):
        if self.action == 'create':
            return [IsAuthenticated(), NotAuditor()]
        return [IsAuthenticated()]

    def perform_create(self, serializer):
        serializer.save(requester=self.request.user.username)