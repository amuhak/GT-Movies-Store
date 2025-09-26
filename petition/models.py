from django.db import models
from django.contrib.auth.models import User


# Create your models here.
class Petition(models.Model):
    id = models.AutoField(primary_key=True)
    movieName = models.CharField(max_length=255)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    votes = models.IntegerField(default=0)
