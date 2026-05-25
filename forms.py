from django import forms
from .models import Enquiry

class EnquiryForm(forms.ModelForm):
    class Meta:
        model = Enquiry
        fields = ['name', 'email', 'phone', 'company', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Full Name *'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email Address *'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone / WhatsApp Number *'}),
            'company': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Company Name (optional)'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Your Message / Requirements *'}),
        }
