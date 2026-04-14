from django.urls import path

from . import views

urlpatterns = [
    path('', views.internship_list, name='home'),
    path('internships/', views.internship_list, name='internship_list'),
    path('internships/<int:pk>/', views.internship_detail, name='internship_detail'),
    path('internships/<int:pk>/apply/', views.apply, name='apply'),
    path('add-internship/', views.add_internship, name='add_internship'),
    path('applications/', views.applications_list, name='applications_list'),
    path('candidates/<int:student_id>/', views.candidate_detail, name='candidate_detail'),
]
