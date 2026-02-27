import re
from rest_framework import serializers
from .models import Employee, Attendance


def _pk_to_str(value):
    if value is None:
        return value
    return str(value)


class EmployeeSerializer(serializers.ModelSerializer):
    id = serializers.SerializerMethodField()

    class Meta:
        model = Employee
        fields = ["id", "employee_id", "full_name", "email", "department", "created_at"]
        read_only_fields = ["id", "created_at"]

    def get_id(self, obj):
        return _pk_to_str(obj.pk)

    def validate_employee_id(self, value):
        value = (value or "").strip()
        if not value:
            raise serializers.ValidationError("Employee ID is required.")
        if not re.match(r"^[A-Za-z0-9\-_]+$", value):
            raise serializers.ValidationError(
                "Employee ID can only contain letters, numbers, hyphens, and underscores."
            )
        return value

    def validate_full_name(self, value):
        if not (value or "").strip():
            raise serializers.ValidationError("Full name is required.")
        return value.strip()

    def validate_email(self, value):
        if not value:
            raise serializers.ValidationError("Email is required.")
        value = value.strip().lower()
        if not re.match(r"^[^\s@]+@[^\s@]+\.[^\s@]+$", value):
            raise serializers.ValidationError("Enter a valid email address.")
        return value

    def validate_department(self, value):
        if not (value or "").strip():
            raise serializers.ValidationError("Department is required.")
        return value.strip()


class AttendanceSerializer(serializers.ModelSerializer):
    id = serializers.SerializerMethodField()
    employee = serializers.SerializerMethodField()
    employee_id = serializers.CharField(source="employee.employee_id", read_only=True)
    employee_name = serializers.CharField(source="employee.full_name", read_only=True)

    class Meta:
        model = Attendance
        fields = [
            "id",
            "employee",
            "employee_id",
            "employee_name",
            "date",
            "status",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]

    def get_id(self, obj):
        return _pk_to_str(obj.pk)

    def get_employee(self, obj):
        return _pk_to_str(obj.employee_id) if obj.employee_id else None

    def validate_date(self, value):
        if not value:
            raise serializers.ValidationError("Date is required.")
        return value

    def validate_status(self, value):
        if value not in (Attendance.Status.PRESENT, Attendance.Status.ABSENT):
            raise serializers.ValidationError(
                "Status must be 'Present' or 'Absent'."
            )
        return value

    def validate(self, attrs):
        employee = attrs.get("employee")
        date = attrs.get("date")
        if not employee or not date:
            return attrs
        instance = self.instance
        qs = Attendance.objects.filter(employee=employee, date=date)
        if instance:
            qs = qs.exclude(pk=instance.pk)
        if qs.exists():
            raise serializers.ValidationError(
                {"date": "Attendance for this employee on this date already exists."}
            )
        return attrs


class AttendanceCreateSerializer(serializers.ModelSerializer):
    employee_id = serializers.CharField(write_only=True)

    class Meta:
        model = Attendance
        fields = ["id", "employee_id", "date", "status", "created_at"]
        read_only_fields = ["id", "created_at"]

    def to_representation(self, instance):
        data = super().to_representation(instance)
        if instance is not None and "id" in data:
            data["id"] = _pk_to_str(instance.pk)
        return data

    def validate_status(self, value):
        if value not in (Attendance.Status.PRESENT, Attendance.Status.ABSENT):
            raise serializers.ValidationError(
                "Status must be 'Present' or 'Absent'."
            )
        return value

    def validate_employee_id(self, value):
        value = (value or "").strip()
        if not value:
            raise serializers.ValidationError("Employee ID is required.")
        try:
            Employee.objects.get(employee_id=value)
        except Employee.DoesNotExist:
            raise serializers.ValidationError(
                "No employee found with this Employee ID."
            )
        return value

    def validate(self, attrs):
        emp_id = attrs.pop("employee_id")
        employee = Employee.objects.get(employee_id=emp_id)
        attrs["employee"] = employee
        date = attrs.get("date")
        if not date:
            raise serializers.ValidationError({"date": "Date is required."})
        instance = self.instance
        qs = Attendance.objects.filter(employee=employee, date=date)
        if instance:
            qs = qs.exclude(pk=instance.pk)
        if qs.exists():
            raise serializers.ValidationError(
                {"date": "Attendance for this employee on this date already exists."}
            )
        return attrs
