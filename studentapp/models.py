from django.db import models

# Create your models here.
from django.db import models


class Course(models.Model):
    name = models.CharField(max_length=120,unique=True)
    content=models.TextField(blank=True)
    created_at=models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering=('name',)
        indexes=[models.Index(fields=['name'])]

        def __str__(self):
            return self.name



class Student(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email=models.EmailField(unique=True)
    age=models.PositiveIntegerField()
    is_active=models.BooleanField(default=True)
    course=models.ForeignKey(Course,on_delete=models.CASCADE,related_name='students',null=True, blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    class Meta:
        ordering=('-created_at',)
        indexes=[models.Index(fields=['email'])]

    def __str__(self):
        return f'{self.first_name} {self.last_name}'