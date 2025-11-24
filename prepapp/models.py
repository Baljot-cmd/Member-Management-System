from django.db import models
from django.core.exceptions import ValidationError

def emailValidation(value):
    if not value.endswith('gmail.com'):
        raise ValidationError("Email is invalid please enter the correct Email")

def phoneValidation(value):
    if not value.isdigit():
        raise ValidationError("Phone number is invalid please enter the correct Phone number and it should be a number")
    if len(value) != 10:
        raise ValidationError("Phone number is invalid please enter the correct Phone number and it should be 10 digits")

class members(models.Model):
    firstname = models.CharField(max_length=10)
    lastname = models.CharField(max_length=10)
    email = models.EmailField(max_length=255,validators=[emailValidation])
    Phone = models.CharField(max_length=10 , validators=[phoneValidation])

    def __str__(self):
        return self.firstname
