from django.db import models
from django.contrib.auth.models import User

class Student(models.Model):
    ROLE_STUDENT = 'student'
    ROLE_RH = 'rh'
    ROLE_CHOICES = [
        (ROLE_STUDENT, 'Etudiant'),
        (ROLE_RH, 'RH'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=ROLE_STUDENT)
    career = models.CharField(max_length=150, blank=True, default='')
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    projects = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.user.username