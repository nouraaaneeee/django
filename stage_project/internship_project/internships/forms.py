from django import forms
from .models import Internship, Application

class InternshipForm(forms.ModelForm):
    class Meta:
        model = Internship
        fields = ['title', 'company', 'location', 'duration', 'description']


class ApplicationForm(forms.ModelForm):
    phone_number = forms.CharField(max_length=20, required=True, label='Numero de telephone')

    class Meta:
        model = Application
        fields = ['cv', 'motivation_letter']