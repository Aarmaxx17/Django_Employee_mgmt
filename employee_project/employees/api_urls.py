from django.urls import path
from . import api_views

urlpatterns = [
    path('employees/', api_views.EmployeeListCreateAPI.as_view(), name='api_employee_list'),
    path('employees/<int:pk>/', api_views.EmployeeDetailAPI.as_view(), name='api_employee_detail'),
]
