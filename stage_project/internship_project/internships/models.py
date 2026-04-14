from django.db import models
from accounts.models import Student

class Internship(models.Model):
    title = models.CharField(max_length=200)
    company = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    duration = models.CharField(max_length=50)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.title} - {self.company}"

class Application(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    internship = models.ForeignKey(Internship, on_delete=models.CASCADE)
    cv = models.FileField(upload_to='applications/cv/', blank=True, null=True)
    motivation_letter = models.TextField(blank=True, null=True)
    status = models.CharField(
        max_length=50,
        choices=[('pending','Pending'), ('accepted','Accepted'), ('rejected','Rejected')],
        default='pending'
    )
    date_applied = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.user.username} - {self.internship.title}"