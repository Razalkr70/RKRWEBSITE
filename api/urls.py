from django.urls import path
from . import views

urlpatterns = [
    path('sync', views.sync_data, name='sync_data'),
    path('sync/', views.sync_data, name='sync_data_slash'),
    path('leads/', views.leads_list, name='leads_list'),
    path('projects/', views.projects_list, name='projects_list'),
    path('invoices/', views.invoices_list, name='invoices_list'),
    path('schedules/', views.schedules_list, name='schedules_list'),
]
