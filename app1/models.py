from django.db import models
class school(models.Model):
    school_rid = models.IntegerField(unique=True)
    school_name = models.CharField(max_length=50)
    school_owner = models.CharField(max_length=50)

