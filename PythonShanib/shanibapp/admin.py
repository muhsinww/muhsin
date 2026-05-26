from django.contrib import admin

from shanibapp import models
from shanibapp.models import Student

# Register your models here.
admin.site.register(models.Student)
