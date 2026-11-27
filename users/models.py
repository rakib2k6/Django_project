from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    roll = models.IntegerField(unique=True)
    email = models.EmailField()
    created = models.DateTimeField(
        auto_now_add=True)

    def __str__(self):
        return self.name