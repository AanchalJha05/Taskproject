from django.db import models
# Create your models here.
class Task(models.Model):
    Sno = models.AutoField(primary_key=True, auto_created=True) 
    name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.Sno}-{self.name}"
    
    

