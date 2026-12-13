from django.db import models

# Create your models here.


class Login(models.Model):
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    type=models.CharField(max_length=100)

class Doctor(models.Model):
    Name=models.CharField(max_length=100)
    gender=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    Age=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    post=models.CharField(max_length=100)
    pin=models.CharField(max_length=100)
    photo=models.CharField(max_length=500)
    district=models.CharField(max_length=100)
    status=models.CharField(max_length=100)
    phone= models.CharField(max_length=100)
    Specialization=models.CharField(max_length=100,default="")
    LOGIN=models.ForeignKey(Login,on_delete=models.CASCADE)


class Disease(models.Model):
    Name = models.CharField(max_length=100)
    photo = models.CharField(max_length=500)
    Description = models.CharField(max_length=100)



class Symptom(models.Model):
    Symptom= models.CharField(max_length=100)
    DISEASE= models.ForeignKey(Disease, on_delete=models.CASCADE)


class Patient(models.Model):
    Photo=models.CharField(max_length=100)
    gender=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    Name=models.CharField(max_length=500)
    Age=models.CharField(max_length=100)
    Place=models.CharField(max_length=100)
    post=models.CharField(max_length=100)
    Pin=models.CharField(max_length=100)
    District=models.CharField(max_length=500)
    LOGIN = models.ForeignKey(Login, on_delete=models.CASCADE)



class Feedback(models.Model):
    Feedback=models.CharField(max_length=100)
    Date=models.DateField()
    PATIENT= models.ForeignKey(Patient, on_delete=models.CASCADE)



class Doctorreview(models.Model):
    Reviews= models.CharField(max_length=100)
    Rating= models.CharField(max_length=100)
    Date=models.DateField()
    PATIENT = models.ForeignKey(Patient, on_delete=models.CASCADE)
    DOCTOR = models.ForeignKey(Doctor, on_delete=models.CASCADE)



class Shedule(models.Model):
    Fromtime = models.CharField(max_length=100)
    Totime= models.CharField(max_length=100)
    Date = models.CharField(max_length=100)
    DOCTOR= models.ForeignKey(Doctor, on_delete=models.CASCADE)


class Appoinment(models.Model):
    Date = models.CharField(max_length=500)
    Status = models.CharField(max_length=100)
    PATIENT = models.ForeignKey(Patient, on_delete=models.CASCADE)
    SHEDULE= models.ForeignKey(Shedule, on_delete=models.CASCADE)


class Chat(models.Model):
    Chat= models.CharField(max_length=100)
    Date = models.CharField(max_length=500)
    FROM = models.ForeignKey(Login, on_delete=models.CASCADE,related_name='flogin')
    TO = models.ForeignKey(Login, on_delete=models.CASCADE,related_name='tlogin')


class Patientreview(models.Model):
    Reviews = models.CharField(max_length=100)
    Rating = models.CharField(max_length=100)
    Date = models.DateField()
    PATIENT = models.ForeignKey(Patient, on_delete=models.CASCADE)


