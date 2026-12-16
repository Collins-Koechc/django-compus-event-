from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=77, unique=True)

    def __str__(self):
        return self.name

class Event(models.Model):
    organizer = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=99)
    venue = models.CharField(max_length=120)
    poster = models.ImageField(upload_to='posters/', blank=True, null=True)
    capacity = models.PositiveIntegerField(default=50)
    tags = models.ManyToManyField(Category, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
