from django.urls import path
from .views import ClientListView, ClientDetailView

from .views import (
    DashboardView,
    LeadListView,
    LeadCreateView,
    LeadUpdateView,
    LeadDeleteView,
    convert_to_client,
)

urlpatterns = [
    path('', DashboardView.as_view(), name='dashboard'),

    path('leads/', LeadListView.as_view(), name='lead_list'),
    path('leads/add/', LeadCreateView.as_view(), name='lead_add'),
    path('leads/<int:pk>/edit/', LeadUpdateView.as_view(), name='lead_edit'),
    path('leads/<int:pk>/delete/', LeadDeleteView.as_view(), name='lead_delete'),
    path('leads/<int:pk>/convert/', convert_to_client, name='lead_convert'),
    path('clients/', ClientListView.as_view(), name='client_list'),
    path('clients/<int:pk>/', ClientDetailView.as_view(), name='client_detail'),

]
