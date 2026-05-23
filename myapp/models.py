from django.db import models

# Create your models here.

from django.contrib.auth.models import User

class hospital_table(models.Model):
    LOGIN=models.ForeignKey(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    post= models.CharField(max_length=100)
    phone = models.BigIntegerField()
    email=models.CharField(max_length=100)
    status=models.CharField(max_length=100)
    latitude=models.FloatField()
    longititude=models.FloatField()



class user_table(models.Model):
    LOGIN=models.ForeignKey(User,on_delete=models.CASCADE)
    # hospial=models.ForeignKey(hospital_table,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    phone = models.BigIntegerField()
    email=models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=100)
    blood_group=models.CharField(max_length=100)

class organ_table(models.Model):
    blood_group=models.CharField(max_length=100)
    organ = models.CharField(max_length=100)
    type= models.CharField(max_length=100)
    details = models.CharField(max_length=100)


class complaint_table(models.Model):
    complaint=models.CharField(max_length=100)
    date= models.DateField()
    reply= models.CharField(max_length=100)
    USER=models.ForeignKey(user_table,on_delete=models.CASCADE)

class feedback_table(models.Model):
    USER=models.ForeignKey(user_table,on_delete=models.CASCADE)
    feedback = models.CharField(max_length=100)
    date= models.DateField()
    rating= models.FloatField()

class blood_bank_table(models.Model):
    LOGIN=models.ForeignKey(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    hospital_id = models.ForeignKey(hospital_table,on_delete=models.CASCADE)
    place= models.CharField(max_length=100)
    phone = models.BigIntegerField()
    email=models.CharField(max_length=100)
    latitude=models.FloatField()
    longititude=models.FloatField()

class organ_doner_details_table(models.Model):
    HOSPITAL=models.ForeignKey(hospital_table,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    age= models.IntegerField()
    gender= models.CharField(max_length=100)
    blood_group=models.CharField(max_length=100)
    phone = models.BigIntegerField()
    email=models.CharField(max_length=100)
    organ_type=models.CharField(max_length=100)


class patient_table(models.Model):
    LOGIN=models.ForeignKey(User,on_delete=models.CASCADE)
    hospial=models.ForeignKey(hospital_table,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    phone = models.BigIntegerField()
    email=models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=100)
    blood_group=models.CharField(max_length=100)
    organ_type=models.CharField(max_length=100)

class blood_request_table(models.Model):
    blood_group=models.CharField(max_length=100)
    blood_unit=models.CharField(max_length=100)
    details = models.CharField(max_length=100)
    status= models.CharField(max_length=100)
    date = models.DateField()
    LOGIN = models.ForeignKey(User,on_delete=models.CASCADE)

class blood_response_table(models.Model):
    date = models.DateField()
    LOGIN = models.ForeignKey(User, on_delete=models.CASCADE)
    REQUEST = models.ForeignKey(blood_request_table, on_delete=models.CASCADE)

class orgen_request_table(models.Model):
    donar=models.ForeignKey(organ_doner_details_table,on_delete=models.CASCADE)
    hospital=models.ForeignKey(hospital_table,on_delete=models.CASCADE)
    PATIENT=models.ForeignKey(patient_table,on_delete=models.CASCADE)
    requestt= models.CharField(max_length=100)
    date = models.DateField()
    status = models.CharField(max_length=100)



class patienttopatient_table(models.Model):
    patient=models.ForeignKey(patient_table,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    age= models.IntegerField()
    gender= models.CharField(max_length=100)
    blood_group=models.CharField(max_length=100)
    organ=models.CharField(max_length=100)
    phone = models.BigIntegerField()
    details=models.CharField(max_length=100)


class patienttopatient_request_table(models.Model):
    patient=models.ForeignKey(patient_table,on_delete=models.CASCADE)
    patienttopatient=models.ForeignKey(patienttopatient_table,on_delete=models.CASCADE)
    req=models.CharField(max_length=100)
    status=models.CharField(max_length=100)
    date=models.DateField()



class Blood_update_table(models.Model):
    Blood_group=models.CharField(max_length=100)
    countt=models.IntegerField()






