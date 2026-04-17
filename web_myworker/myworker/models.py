from django.db import models

class Company(models.Model):
    company_name = models.CharField(max_length=100)
    inn = models.CharField(max_length=10)
    legal_address = models.CharField(max_length=100)
    phone = models.CharField()
    def __str__(self):
        return self.company_name

class Employee(models.Model):
    employee_fio = models.CharField()
    passport_series = models.CharField(max_length=4)
    passport_number = models.CharField(max_length=6)
    address = models.CharField()
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    position = models.CharField()
    start_date = models.DateField()
    def __str__(self):
        return self.employee_fio

