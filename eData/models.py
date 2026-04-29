from django.db import models


class Employee(models.Model):

    name = models.CharField(max_length=50)

    email = models.EmailField()

    phone = models.CharField(max_length=15)

    hired_date = models.DateField()

    job_title = models.CharField(max_length=50)

    salary = models.FloatField()

    def __str__(self):

        return self.name