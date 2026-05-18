from django import forms
from .models import Inquiry


class InquiryForm(forms.ModelForm):
    class Meta:
        model = Inquiry
        fields = ['name', 'email', 'phone', 'package', 'event_date', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Your Full Name',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-input',
                'placeholder': 'your@email.com',
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'e.g. 09XXXXXXXXX',
            }),
            'package': forms.Select(attrs={
                'class': 'form-input',
            }),
            'event_date': forms.DateInput(attrs={
                'class': 'form-input',
                'type': 'date',
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-input',
                'placeholder': 'Tell us about your event, theme, number of guests...',
                'rows': 5,
            }),
        }
        labels = {
            'event_date': 'Event Date (optional)',
        }
