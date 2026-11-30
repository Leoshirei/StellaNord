from django.db import models

# Create your models here.
class Person(models.Model):
    ACCOUNT_TYPE = {
        "A": "Admin",
        "M": "Mid",
        "U": "User",
    }
    username = models.CharField(max_length = 255)
    first_name = models.CharField(max_length = 255)
    last_name = models.CharField(max_length = 255)
    password = models.CharField(max_length = 255)
    account_type = models.CharField(max_length = 10, choices = ACCOUNT_TYPE)