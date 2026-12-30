from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    """Har User ka role store karne ke liye simple table (patient / doctor / admin)."""
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, default='patient')

    def __str__(self):
        return f"{self.user.username} ({self.role})"


class Appointment(models.Model):
    """Simple Clinic Appointment model stored in SQLite (db.sqlite3)."""
    # Kis user ne appointment book ki (RBAC ke liye)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    patient_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    doctor_name = models.CharField(max_length=100)
    appointment_date = models.DateField()
    appointment_time = models.TimeField()
    reason = models.CharField(max_length=200)
    status = models.CharField(max_length=20, default='Pending')

    def __str__(self):
        return f"{self.patient_name} - {self.doctor_name} ({self.appointment_date})"
