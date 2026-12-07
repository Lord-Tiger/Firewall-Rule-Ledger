"""
URL configuration for FirewallRuleLedger project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from fw_rules.views import FirewallRequestViewSet, HomeView     #Pages I added to django such as firewall requests page, homepage etc.

request_list = FirewallRequestViewSet.as_view({'get': 'list', 'post': 'create'})
request_detail = FirewallRequestViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'})

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/requests/', request_list, name='request-list'),
    path('api/requests/<int:pk>/', request_detail, name='request-detail'),
    path('auth/', include('rest_framework.urls')),
    path('', HomeView.as_view(), name='home'),
]
