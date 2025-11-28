from django.db import models

# Create your models here.

class student(models.Model):
    name=models.CharField(max_length=50)
    reg =models.IntegerField()
    image = models.ImageField()

    def __str__(self):
        return self.name

class movie(models.Model):
    moviename=models.CharField(max_length=50)
    desc=models.TextField()
    image=models.ImageField()

    def __str__(self):
        return self.moviename