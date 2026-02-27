import logging

from django.conf import settings
from django.db import IntegrityError
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Employee, Attendance
from .serializers import (
    EmployeeSerializer,
    AttendanceSerializer,
    AttendanceCreateSerializer,
)

logger = logging.getLogger(__name__)


@api_view(["GET", "POST"])
def employee_list(request):
    if request.method == "GET":
        try:
            employees = Employee.objects.all()
            serializer = EmployeeSerializer(employees, many=True)
            return Response(serializer.data)
        except Exception as e:
            logger.exception("employee_list GET failed")
            return Response(
                {
                    "error": "Failed to load employees.",
                    "details": str(e) if settings.DEBUG else None,
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
    serializer = EmployeeSerializer(data=request.data)
    if serializer.is_valid():
        try:
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except IntegrityError:
            return Response(
                {
                    "error": "An employee with this Employee ID or Email already exists.",
                    "details": None,
                },
                status=status.HTTP_400_BAD_REQUEST,
            )
    return Response(
        {"error": "Validation failed", "details": serializer.errors},
        status=status.HTTP_400_BAD_REQUEST,
    )


@api_view(["GET", "DELETE"])
def employee_detail(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == "GET":
        serializer = EmployeeSerializer(employee)
        return Response(serializer.data)
    employee.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(["GET", "POST"])
def attendance_list(request):
    if request.method == "GET":
        try:
            qs = Attendance.objects.all()
            try:
                qs = qs.select_related("employee")
            except Exception:
                pass
            employee_id = request.query_params.get("employee_id")
            date = request.query_params.get("date")
            if employee_id:
                qs = qs.filter(employee__employee_id=employee_id)
            if date:
                qs = qs.filter(date=date)
            serializer = AttendanceSerializer(qs, many=True)
            return Response(serializer.data)
        except Exception as e:
            logger.exception("attendance_list GET failed")
            return Response(
                {
                    "error": "Failed to load attendance.",
                    "details": str(e) if settings.DEBUG else None,
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
    serializer = AttendanceCreateSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        out = AttendanceSerializer(serializer.instance)
        return Response(out.data, status=status.HTTP_201_CREATED)
    return Response(
        {"error": "Validation failed", "details": serializer.errors},
        status=status.HTTP_400_BAD_REQUEST,
    )


@api_view(["GET"])
def attendance_by_employee(request, employee_pk):
    get_object_or_404(Employee, pk=employee_pk)
    qs = Attendance.objects.filter(employee_id=employee_pk)
    try:
        qs = qs.select_related("employee")
    except Exception:
        pass
    date = request.query_params.get("date")
    if date:
        qs = qs.filter(date=date)
    serializer = AttendanceSerializer(qs, many=True)
    return Response(serializer.data)
