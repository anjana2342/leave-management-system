from django.db import models
from django.core.mail import send_mail

# Create your models here.

class Student(models.Model):
    student_name=models.CharField(max_length=200)
    student_class=models.CharField(max_length=200)
    student_department=models.CharField(max_length=200)
    student_email=models.EmailField(max_length=200)
    phone_number=models.CharField(max_length=15)
    username=models.CharField(max_length=200)
    password=models.CharField(max_length=200)

class Leave(models.Model):
    student=models.ForeignKey(Student,on_delete=models.CASCADE)
    subject=models.CharField(max_length=200)
    reason=models.TextField()
    from_date=models.DateField()
    to_date=models.DateField()
    status=models.CharField(max_length=20,choices=[('Pending','Pending'),('Approved','Approved'),('Rejected','Rejected')],default='Pending')
    approved_date=models.DateField(null=True,blank=True)

class Teacher(models.Model):
    teacher_name=models.CharField(max_length=200)
    teacher_email=models.EmailField(max_length=200)
    teacher_phone_number=models.CharField(max_length=15)
    teacher_subject=models.CharField(max_length=200)
    teacher_department=models.CharField(max_length=200)
    teacher_username=models.CharField(max_length=200)
    teacher_password=models.CharField(max_length=200)
    is_approved=models.BooleanField(default=False)

    def __str__(self):
        return self.teacher_name
    
    def save(self, *args, **kwargs):
        if self.pk:
            old=Teacher.objects.get(pk=self.pk)
            if not old.is_approved and self.is_approved:
                send_mail(
                    subject="your account has been approved",
                    message= f"hello {self.teacher_name},\n\n your account has been approved by the admin ,you can now log in to your dashboard.\n\n Thank You",
                    from_email="anjananju19001@gmail.com",
                    recipient_list=[self.teacher_email],
                    fail_silently=False,


                    

                )
        super().save(*args,**kwargs)