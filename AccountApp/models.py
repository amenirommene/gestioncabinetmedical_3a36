from django.utils import timezone

from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, RegexValidator
from django.core.exceptions import ValidationError
# Create your models here.
phone_validator = RegexValidator(  
    regex=r'^\d{8}$', 
    message="Le téléphone doit contenir exactement 8 chiffres.",  
    code="invalid_phone"
)
#validateur personnalisé 
def validate_past_date(value):  
    if value >= timezone.localdate(): 
        raise ValidationError( 
            "La date de naissance doit être antérieure à la date du jour."  
        )
class User(AbstractUser):
    pass
class Speciality(models.Model):
    name=models.CharField(max_length=50,unique=True)
    class Meta:
        verbose_name="Specialité"
        verbose_name_plural="Specialités"
class Doctor(User):
    licence_number=models.CharField(max_length=6, unique=True, validators=[MinLengthValidator(6)])
    speclities=models.ManyToManyField(Speciality,related_name='doctors')
    class Meta:
            verbose_name="Docteur"
            verbose_name_plural="Docteurs"
class Patient(User):
  
    national_id=models.CharField(max_length=8,unique=True, validators=[RegexValidator(  
    regex=r'^\d{8}$', 
    message="Le cin doit contenir exactement 8 chiffres.",  
    code="cin_invalid"
)  ])
    phone=models.CharField(null=True, blank=True,max_length=8,unique=True, validators=[phone_validator])
    birth_date=models.DateField(null=True, blank=True, validators=[validate_past_date])
    class Meta:
                verbose_name="Patient"
                verbose_name_plural="Patients"