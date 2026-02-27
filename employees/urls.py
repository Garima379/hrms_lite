from django.urls import path
from . import views

urlpatterns = [
    path("employees/", views.employee_list),
    path("employees/<str:pk>/", views.employee_detail),
    path("attendance/", views.attendance_list),
    path("attendance/employee/<str:employee_pk>/", views.attendance_by_employee),
]
