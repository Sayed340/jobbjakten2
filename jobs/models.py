from django.db import models

class Job(models.Model):
    STATUS_CHOICES = [
        ('sokt', 'Sökt - Väntar på svar'),
        ('intervju', 'Intervju!'),
        ('nej', 'Tack, men nej'),
        ('fick_jobbet', 'Fått jobbet!'),
    ]

    company = models.CharField(max_length=200)
    position = models.CharField(max_length=200)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='sokt')
    date_applied = models.DateField(auto_now_add=True)
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.company} - {self.position}"