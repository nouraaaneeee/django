from django.shortcuts import render, get_object_or_404, redirect
from .models import Internship, Application
from .forms import InternshipForm, ApplicationForm
from accounts.models import Student
from django.contrib.auth.decorators import login_required
from django.contrib import messages


def _require_rh(user):
    profile, _ = Student.objects.get_or_create(user=user)
    return profile.role == Student.ROLE_RH

def internship_list(request):
    internships = Internship.objects.all()
    return render(request, 'internships/internship_list.html', {'internships': internships})

def internship_detail(request, pk):
    internship = get_object_or_404(Internship, pk=pk)
    return render(request, 'internships/internship_detail.html', {'internship': internship})

@login_required
def apply(request, pk):
    internship = get_object_or_404(Internship, pk=pk)
    student, _ = Student.objects.get_or_create(user=request.user)

    if student.role != Student.ROLE_STUDENT:
        messages.error(request, "Seuls les etudiants peuvent postuler.")
        return redirect('internship_detail', pk=pk)

    if request.method == 'POST':
        form = ApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            student.phone_number = form.cleaned_data['phone_number']
            student.save(update_fields=['phone_number'])

            application = form.save(commit=False)
            application.student = student
            application.internship = internship
            application.save()
            messages.success(request, "Candidature envoyee avec succes.")
            return redirect('internship_list')
    else:
        form = ApplicationForm(initial={'phone_number': student.phone_number or ''})

    return render(request, 'internships/apply_form.html', {'form': form, 'internship': internship})


@login_required
def add_internship(request):
    if not _require_rh(request.user):
        messages.error(request, "Acces reserve au role RH.")
        return redirect('internship_list')

    if request.method == 'POST':
        form = InternshipForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('internship_list')
    else:
        form = InternshipForm()

    return render(request, 'internships/add_intership.html', {'form': form})


@login_required
def applications_list(request):
    if not _require_rh(request.user):
        messages.error(request, "Acces reserve au role RH.")
        return redirect('internship_list')

    applications = Application.objects.select_related('student__user', 'internship').order_by('-date_applied')
    return render(request, 'internships/applications_list.html', {'applications': applications})


@login_required
def candidate_detail(request, student_id):
    if not _require_rh(request.user):
        messages.error(request, "Acces reserve au role RH.")
        return redirect('internship_list')

    candidate = get_object_or_404(Student.objects.select_related('user'), pk=student_id)
    candidate_applications = Application.objects.select_related('internship').filter(student=candidate).order_by('-date_applied')

    context = {
        'candidate': candidate,
        'candidate_applications': candidate_applications,
    }
    return render(request, 'internships/candidate_detail.html', context)