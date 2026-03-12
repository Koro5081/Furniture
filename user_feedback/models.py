
from django.db import models

class Feedback(models.Model):
    name=models.CharField(max_length=200)
    role=models.CharField(max_length=200,blank=True)
    message=models.TextField()
    rating=models.PositiveSmallIntegerField()
    is_approved=models.BooleanField(default=False)
    submitted_at=models.DateTimeField(auto_now_add=True)
