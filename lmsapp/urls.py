from django.urls import path
from .import views

urlpatterns=[
    path('',views.home,name="home"),
    path("register/student",views.student_register,name="student_register"),
    path("register/teacher",views.teacher_register,name="teacher_register"),
    path("login/student",views.student_login,name="student_login"),
    path("login/teacher",views.teacher_login,name="teacher_login"),
    path('studentdash_login/',views.studentdash_login,name='studentdash_login'),
    path('student_dashboard/',views.student_dashboard,name="student_dashboard"),
    path('profile/',views.profile,name="profile"),
    path('student_edit/',views.student_edit,name="student_edit"),
    path('student_leave/',views.student_leave,name="student_leave"),
    path('student_logout/',views.student_logout,name="student_logout"),
    path('student_delete/',views.student_delete,name="student_delete"),
    path('teacherdash_login/',views.teacherdash_login,name='teacherdash_login'),
    path('teacher_dashboard/',views.teacher_dashboard,name='teacher_dashboard'),
    path('teacher_profile/',views.teacher_profile,name='teacher_profile'),
    path('teacher_edit/',views.teacher_edit,name='teacher_edit'),
    path('teacher_student_details/',views.teacher_student_details,name='teacher_student_details'),
    path('teacher_leave_details/',views.teacher_leave_details,name='teacher_leave_details'),
    path('teacher_logout/',views.teacher_logout,name="teacher_logout"),
    path('teacher_delete/',views.teacher_delete,name="teacher_delete"),
    path('update_leave_details/<int:leave_id>/',views.update_leave_details,name='update_leave_details'),
    path('teacher_approved_leave_details/',views.teacher_approved_leave_details,name='teacher_approved_leave_details'),
    path('student_leave_status/',views.student_leave_status,name='student_leave_status'),
   

]