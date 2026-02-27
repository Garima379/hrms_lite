import re
from django.db import models


def validate_employee_id(value):
    if not value or not value.strip():
        raise models.ValidationError("Employee ID cannot be empty.")
    if not re.match(r"^[A-Za-z0-9\-_]+$", value.strip()):
        raise models.ValidationError(
            "Employee ID can only contain letters, numbers, hyphens, and underscores."
        )


class Employee(models.Model):
    employee_id = models.CharField(
        max_length=50, unique=True, validators=[validate_employee_id]
    )
    full_name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["full_name"]

    def __str__(self):
        return f"{self.employee_id} - {self.full_name}"


class Attendance(models.Model):
    class Status(models.TextChoices):
        PRESENT = "Present", "Present"
        ABSENT = "Absent", "Absent"

    employee = models.ForeignKey(
        Employee, on_delete=models.CASCADE, related_name="attendances"
    )
    date = models.DateField()
    status = models.CharField(max_length=10, choices=Status.choices)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-date", "employee"]
        constraints = [
            models.UniqueConstraint(
                fields=["employee", "date"], name="unique_employee_date"
            )
        ]

    def __str__(self):
        return f"{self.employee.employee_id} - {self.date} - {self.status}"
