from django.db import models
from django.contrib.auth.models import User

#используем две модели Room и Booking

class Room(models.Model):
    number = models.CharField(max_length=10)
    
    def __str__(self):
        return f"Аудитория {self.number}"

class Booking(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()
    created = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user} → {self.room} ({self.date})"
