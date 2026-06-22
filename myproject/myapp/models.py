from django.db import models

# Create your models here.
class Student(models.Model):
    names=models.TextField()
    age=models.IntegerField()
    email=models.EmailField(unique=True)
    course=models.CharField(max_length=100)
    semester=models.IntegerField()
    phone=models.CharField(max_length=15)



    def __str__(self): 
        return self.names
