from django.shortcuts import render,redirect
from .models  import Student
from django.contrib import messages
from .models import Leave
from django.contrib.auth import  logout
from .models import Teacher
from datetime import date
from django.core.mail import send_mail
# Create your views here.
def home(request):
    return render(request,"index.html")

def student_register(request):
    if request.method == "POST":
        student_name=request.POST.get("student_name")
        student_class=request.POST.get("student_class")
        student_department=request.POST.get("student_department")
        student_email=request.POST.get("student_email")
        phone_number=request.POST.get("phone_number")
        username=request.POST.get("username")
        password=request.POST.get("password")

        if not all([student_name,student_class,student_department,student_email,phone_number,username,password]):
            return render(request,"student_register.html",{"error":"please fill all fields"})
        Student(student_name=student_name,student_class=student_class,student_department=student_department,student_email=student_email,phone_number=phone_number,username=username,password=password).save()
        return render(request,"student_register.html",{"success":"Registration successfull"})
        
    return render(request,"student_register.html")



def student_login(request):
    return render(request,"student_login.html")

def studentdash_login(request):
    if request.method == "POST":
        username=request.POST.get("username")
        password=request.POST.get("password")
        st=Student.objects.filter(username=username,password=password)
        if st:
            student_details=Student.objects.get(username=username,password=password)
            id=student_details.id
            student_name=student_details.student_name
            request.session['id']=id
            request.session['student_name']=student_name
            return redirect("student_dashboard")
        else:
            messages.error(request,"incorrect username or password")
            return render(request,"student_login.html")
        
    else:
        return render(request,"index.html")
    
def student_dashboard(request):
    id=request.session['id']
    student_name=request.session['student_name']
    return render(request,"student_dashboard.html",{'id':id,'student_name':student_name})


def profile(request):
    id=request.session['id']
    student_details=Student.objects.get(id=id)
    return render(request,"student_profile.html",{'student_details':student_details})

def student_edit(request):
    id=request.session['id']
    student_details=Student.objects.get(id=id)
    if request.method == "POST":
        student_name=request.POST.get("student_name")
        student_class=request.POST.get("student_class")
        student_department=request.POST.get("student_department")
        student_email=request.POST.get("student_email")
        phone_number=request.POST.get("phone_number")
        username=request.POST.get("username")
        password=request.POST.get("password")

        student_details.student_name=student_name
        student_details.student_class=student_class
        student_details.student_department=student_department
        student_details.student_email=student_email
        student_details.phone_number=phone_number
        student_details.username=username
        student_details.password=password
        student_details.save()
        messages.success(request,"Profile updated successfully")
        return redirect("profile")
        
    return render(request,"student_edit.html",{'student_details':student_details})

def student_leave(request):
    student_id=request.session.get('id')
    student=Student.objects.get(id=student_id)
    if request.method == "POST":
        subject=request.POST.get("subject")
        reason=request.POST.get("reason")
        from_date=request.POST.get("from_date")
        to_date=request.POST.get("to_date")
        Leave(student=student,subject=subject,reason=reason,from_date=from_date,to_date=to_date).save()
        messages.success(request,"Leave application submitted successfully.Please wait for approval.")
        
    return render(request,"student_apply_leave.html",{'student_details':student})

def student_logout(request):
    logout(request)
    return redirect("home")

def student_delete(request):
    id=request.session['id']
    student_details=Student.objects.get(id=id)
    student_details.delete()
    logout(request)
    return redirect("home")


def teacher_register(request):
    if request.method == "POST":
        teacher_name=request.POST.get("teacher_name")
        teacher_email=request.POST.get("teacher_email")
        teacher_phone_number=request.POST.get("teacher_phone_number")
        teacher_subject=request.POST.get("teacher_subject")
        teacher_department=request.POST.get("teacher_department")
        teacher_username=request.POST.get("teacher_username")
        teacher_password=request.POST.get("teacher_password")
        Teacher(teacher_name=teacher_name,teacher_email=teacher_email,teacher_phone_number=teacher_phone_number,teacher_subject=teacher_subject,teacher_department=teacher_department,teacher_username=teacher_username,teacher_password=teacher_password).save()
        return render(request,"teacher_register.html",{"success":"Registration successfull"})
    return render(request,"teacher_register.html")

def teacher_login(request):
    return  render(request,"teacher_login.html")

def teacherdash_login(request):
    if request.method == "POST":
        teacher_username = request.POST.get("teacher_username")
        teacher_password = request.POST.get("teacher_password")
        teacher_email = request.POST.get("teacher_email")
        
        try:
            teacher = Teacher.objects.get(
                teacher_username=teacher_username,
                teacher_password=teacher_password
            )
        except Teacher.DoesNotExist:
            messages.error(request, "Incorrect username or password")
            return render(request, "teacher_login.html")
        
        if not teacher.is_approved:
            messages.error(request, "Admin approval pending, please try again later")
            return render(request, "teacher_login.html")
        
       
        request.session['tid'] = teacher.id
        request.session['tname'] = teacher.teacher_name
        

        
        return redirect("teacher_dashboard")
    
    return render(request, "index.html")


def teacher_dashboard(request):
    id=request.session['tid']
    teacher_name=request.session['tname']


    return render(request,"teacher_dashboard.html",{'id':id,'teacher_name':teacher_name})

def teacher_profile(request):
    id=request.session['tid']
    teacher_details=Teacher.objects.get(id=id)
    return render(request,"teacher_profile.html",{'teacher_details':teacher_details})

def teacher_edit(request):
    id=request.session['tid']
    teacher_details=Teacher.objects.get(id=id)
    if request.method == "POST":
        teacher_name=request.POST.get("teacher_name")
        teacher_email=request.POST.get("teacher_email")
        teacher_phone_number=request.POST.get("teacher_phone_number")
        teacher_subject=request.POST.get("teacher_subject")
        teacher_department=request.POST.get("teacher_department")
        teacher_username=request.POST.get("teacher_username")
        teacher_password=request.POST.get("teacher_password")

        teacher_details.teacher_name=teacher_name
        teacher_details.teacher_email=teacher_email
        teacher_details.teacher_phone_number=teacher_phone_number
        teacher_details.teacher_subject=teacher_subject
        teacher_details.teacher_department=teacher_department
        teacher_details.teacher_username=teacher_username
        teacher_details.teacher_password=teacher_password
        teacher_details.save()
        messages.success(request,"Profile updated successfully")
        return redirect("teacher_profile")
        
    return render(request,"teacher_edit.html",{'teacher_details':teacher_details})

def teacher_student_details(request):
    teacher_id=request.session['tid']
    teacher_details=Teacher.objects.get(id=teacher_id)
    students_details=Student.objects.filter(student_department=teacher_details.teacher_department)
    return render(request,"teacher_student_details.html",{'students_details':students_details})

def teacher_leave_details(request):
    teacher_id=request.session['tid']
    teacher_details=Teacher.objects.get(id=teacher_id)
    students=Student.objects.filter(student_department=teacher_details.teacher_department)
    Leave_details=Leave.objects.filter(student__in=students)
    return render(request,"teacher_leave_details.html",{'Leave_details':Leave_details})

def teacher_logout(request):
    logout(request)
    return redirect("home")

def teacher_delete(request):
    id=request.session['tid']
    teacher_details=Teacher.objects.get(id=id)
    teacher_details.delete()
    logout(request)
    return redirect("home")


def update_leave_details(request, leave_id):
    if request.method == "POST":
        action = request.POST.get("action")
        try:
            leave = Leave.objects.get(id=leave_id)
        except Leave.DoesNotExist:
            messages.error(request, "Leave request not found.")
            return redirect("teacher_leave_details")
        
        student_email=leave.student.student_email
        student_name=leave.student.student_name


        if action == "approve":
            leave.status = "Approved"
            leave.approved_date = date.today()
            leave.save()

            send_mail(
                subject="your leave request has been approved",
                message=(
                    f"Hello {student_name},\n\n"
                    f"your leave request from {leave.from_date} to {leave.to_date}"
                    f"has been approved by your teacher \n\n"
                    f"reason:{leave.reason}\n\n"
                    f"Thank You,\n Leave Management system"
                ),
                from_email="anjananju19001@gmail.com",
                recipient_list=[student_email],
                fail_silently=True,
            )




            messages.success(request, "Leave approved successfully.")
        elif action == "reject":
            leave.status = "Rejected"
            leave.save()

            send_mail(
                subject="Your Leave Request Has been rejected",
                message=(
                    f"Hello {student_name},\n\n"
                    f"your leave request from {leave.from_date} to {leave.to_date}"
                    f"has been rejected by your teacher\n\n"
                    f"reason:{leave.reason}\n\n"
                    f"Thank you ,\n leave management system"
                ),
                from_email="anjananju19001@gmail.com",
                recipient_list=[student_email],
                fail_silently=True,

            )
            messages.error(request, "Leave rejected successfully.")

    return redirect("teacher_leave_details")

def teacher_approved_leave_details(request):
    teacher_id=request.session['tid']
    
    teacher_details=Teacher.objects.get(id=teacher_id)
    students=Student.objects.filter(student_department=teacher_details.teacher_department)
    approved_leaves=Leave.objects.filter(student__in=students, status='Approved')


    return render(request,"teacher_approved_details.html",{'approved_leaves':approved_leaves})

def student_leave_status(request):
    student_id=request.session.get('id')
    student=Student.objects.get(id=student_id)
    leave_statuses=Leave.objects.filter(student=student)
    return render(request,"student_leave_status.html",{'leave_statuses':leave_statuses})

        