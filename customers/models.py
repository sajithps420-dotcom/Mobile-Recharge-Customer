from django.db import models

class Customer(models.Model):
    name = models.CharField(max_length=100)
    mobile_number = models.CharField(max_length=20)
    operator = models.CharField(max_length=50)
    plan = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.name} ({self.mobile_number})'
