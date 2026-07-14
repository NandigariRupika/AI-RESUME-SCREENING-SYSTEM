from django import forms
from .models import Job


class JobForm(forms.ModelForm):

    class Meta:
        model = Job

        fields = [
            'title',
            'company',
            'description',
            'required_skills'
        ]

        widgets = {
            'title': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter Job Title'
                }
            ),

            'company': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter Company Name'
                }
            ),

            'description': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter Job Description',
                    'rows': 5
                }
            ),

            'required_skills': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Example: Python, Django, SQL, Machine Learning',
                    'rows': 4
                }
            ),
        }