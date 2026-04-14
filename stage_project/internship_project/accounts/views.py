from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .forms import UserRegisterForm
from .models import Student
from django.contrib import messages

def register_view(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            Student.objects.create(
                user=user,
                role=form.cleaned_data['role'],
                career=form.cleaned_data.get('career', ''),
                phone_number=form.cleaned_data.get('phone_number') or None,
                projects=form.cleaned_data.get('projects') or None,
            )

            messages.success(request, "Account created successfully")
            return redirect('login')
    else:
        form = UserRegisterForm()
    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            student_profile, _ = Student.objects.get_or_create(user=user)
            if student_profile.role == Student.ROLE_RH:
                return redirect('add_internship')
            return redirect('internship_list')
        else:
            messages.error(request, "Invalid credentials")
    return render(request, 'accounts/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')