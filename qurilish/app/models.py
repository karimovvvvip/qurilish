from django.db import models

class Company(models.Model):
    name = models.CharField(max_length=100)
    about = models.TextField()
    address = models.CharField(max_length=200)
    phone = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Building(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    location = models.CharField(max_length=200)
    info = models.TextField()

    def __str__(self):
        return self.name