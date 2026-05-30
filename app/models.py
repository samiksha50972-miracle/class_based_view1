from django.db import models

# Create your models here.

class Topic(models.Model):
    topic_name=models.CharField(primary_key=True)


class Country(models.Model):
    cname=models.CharField(primary_key=True)
    clocation=models.CharField()    