from django.contrib import admin
from .models import student
from .models import movie


# Register your models here.
admin.site.register(student)
admin.site.register(movie)