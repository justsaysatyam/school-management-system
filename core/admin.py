from django.contrib import admin
from .models import (
    SchoolClass, Subject, Admin, AdminProfile, Teacher, Student,
    TeacherPayment, StudentPayment, TeacherAttendance, StudentAttendance,
    Notice, Event, Exam, SchoolInfo, HeroSlide
)


@admin.register(AdminProfile)
class AdminProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone_number']
    search_fields = ['user__username', 'user__email', 'phone_number']



@admin.register(SchoolClass)
class SchoolClassAdmin(admin.ModelAdmin):
    list_display = ['class_name', 'section', 'strength']
    list_filter = ['class_name']
    search_fields = ['class_name', 'section']


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ['subject_name', 'subject_code']
    search_fields = ['subject_name', 'subject_code']


@admin.register(Admin)
class AdminModelAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'role']
    search_fields = ['name', 'email']


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'mobile', 'qualification', 'monthly_salary', 'is_active']
    list_filter = ['is_active', 'qualification', 'class_section']
    search_fields = ['name', 'email', 'mobile']


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['name', 'father_name', 'student_class', 'mobile', 'monthly_fee', 'is_active']
    list_filter = ['is_active', 'student_class']
    search_fields = ['name', 'father_name', 'mobile']


@admin.register(TeacherPayment)
class TeacherPaymentAdmin(admin.ModelAdmin):
    list_display = ['teacher', 'month', 'year', 'paid_amount', 'due_amount', 'status', 'payment_date']
    list_filter = ['status', 'month', 'year']
    search_fields = ['teacher__name']


@admin.register(StudentPayment)
class StudentPaymentAdmin(admin.ModelAdmin):
    list_display = ['student', 'month', 'year', 'paid_amount', 'due_amount', 'status', 'payment_date']
    list_filter = ['status', 'month', 'year']
    search_fields = ['student__name']


@admin.register(TeacherAttendance)
class TeacherAttendanceAdmin(admin.ModelAdmin):
    list_display = ['teacher', 'date', 'status']
    list_filter = ['status', 'date']
    search_fields = ['teacher__name']


@admin.register(StudentAttendance)
class StudentAttendanceAdmin(admin.ModelAdmin):
    list_display = ['student', 'date', 'status']
    list_filter = ['status', 'date']
    search_fields = ['student__name']


@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'priority', 'audience', 'notice_date', 'is_active']
    list_filter = ['category', 'priority', 'audience', 'is_active']
    search_fields = ['title', 'description']


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ['title', 'event_date', 'event_time', 'is_active']
    list_filter = ['is_active', 'event_date']
    search_fields = ['title']


@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = ['exam_name', 'school_class', 'subject', 'exam_date', 'exam_time', 'room_no']
    list_filter = ['school_class', 'exam_date']
    search_fields = ['exam_name']


@admin.register(SchoolInfo)
class SchoolInfoAdmin(admin.ModelAdmin):
    list_display = ['school_name', 'director_name', 'principal_name', 'contact_number', 'email']
    search_fields = ['school_name', 'director_name', 'principal_name']


@admin.register(HeroSlide)
class HeroSlideAdmin(admin.ModelAdmin):
    list_display = ['title', 'media_type', 'is_active', 'display_order', 'created_at']
    list_filter = ['media_type', 'is_active']
    search_fields = ['title', 'subtitle']
