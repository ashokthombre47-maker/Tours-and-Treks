from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.core.exceptions import ValidationError
from .models import CustomUser
from .models import Booking

class CustomUserCreationForm(UserCreationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Choose a username'
        }),
        help_text='Required. 150 characters or fewer. Letters, digits and @/./+/-/_ only.'
    )
    
    first_name = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Enter your first name'
        }),
        required=True
    )
    
    last_name = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Enter your last name'
        }),
        required=True
    )
    
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-input',
            'placeholder': 'Enter your email'
        }),
        required=True
    )
    
    password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-input',
            'placeholder': 'Create a strong password'
        }),
        help_text='Your password must contain at least 8 characters.'
    )
    
    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-input',
            'placeholder': 'Confirm your password'
        })
    )
    
    mobile_no = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Enter 10-digit mobile number'
        }),
        max_length=10,
        help_text='Enter a valid 10-digit Indian mobile number.'
    )
    
    address = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-input',
            'placeholder': 'Enter your complete address',
            'rows': 3
        }),
        required=True
    )
    
    terms = forms.BooleanField(
        required=True,
        widget=forms.CheckboxInput(attrs={
            'class': 'form-check-input'
        }),
        error_messages={'required': 'You must accept the terms and conditions.'}
    )
    
    class Meta:
        model = CustomUser
        fields = ['username', 'first_name', 'last_name', 'email', 'mobile_no', 'address', 'password1', 'password2']
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if CustomUser.objects.filter(email=email).exists():
            raise ValidationError('A user with this email already exists.')
        return email
    
    def clean_mobile_no(self):
        mobile_no = self.cleaned_data.get('mobile_no')
        if not mobile_no.isdigit() or len(mobile_no) != 10:
            raise ValidationError('Please enter a valid 10-digit mobile number.')
        if CustomUser.objects.filter(mobile_no=mobile_no).exists():
            raise ValidationError('A user with this mobile number already exists.')
        return mobile_no

class CustomAuthenticationForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Username or Email'
        })
    )
    
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-input',
            'placeholder': 'Password'
        })
    )


    # kvosa
    # Add this form to your existing forms.py
class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['booking_for_date', 'number_of_people', 'special_requirements']
        widgets = {
            'booking_for_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'number_of_people': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'special_requirements': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

# ADD THIS FORM TO YOUR EXISTING forms.py

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['booking_for_date', 'number_of_people', 'special_requirements']
        widgets = {
            'booking_for_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'number_of_people': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'special_requirements': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }