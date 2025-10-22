from django.db import models

# Create your models here.

class doctor(models.Model):
    username=models.CharField(max_length=20,unique=True)
    password=models.CharField(max_length=10)

    def __str__(self):
        return self.username
    


class user(models.Model):
    username=models.CharField(max_length=20,unique=True)
    password=models.CharField(max_length=10)
    blood=models.CharField(max_length=3)
    gender=models.CharField(max_length=7)
    age=models.PositiveIntegerField()

    def __str__(self):
        return self.username
    
class medicine(models.Model):
    sino=models.IntegerField()
    medicine_name=models.CharField(max_length=30)
    food_time=models.CharField(max_length=10)
    user=models.ForeignKey(user,on_delete=models.CASCADE,related_name='medicines')

    def __str__(self):
        return f"{self.medicine_name}({self.food_time})"
    