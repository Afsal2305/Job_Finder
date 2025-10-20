from django import forms

from .models import Job, Application, Sign
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import UserProfile
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ['title', 'description', 'location', 'salary']

from django.contrib.auth.forms import AuthenticationForm

class LoginForm(AuthenticationForm):
    class Meta:
        fields = ('username', 'password')
        
class ApplicationForm(forms.ModelForm):
    name = forms.CharField(max_length=255, required=True)
    email = forms.EmailField(required=True)

    class Meta:
        model = Application
        fields = ['name', 'email', 'resume', 'cover_letter']



from django import forms
from .models import Sign  # Make sure you're importing your Sign model
from django.contrib.auth.password_validation import validate_password

class SignUpForm(forms.ModelForm):
    password1 = forms.CharField(
        widget=forms.PasswordInput(), 
        label="Password", 
        strip=False,
        help_text="Your password must be at least 8 characters long.",
    )
    password2 = forms.CharField(
        widget=forms.PasswordInput(),
        label="Confirm Password",
        strip=False,
        help_text="Enter the same password as before, for verification.",
    )

    class Meta:
        model = Sign
        fields = ['username', 'email', 'password1', 'password2']

    def clean_email(self):
        email = self.cleaned_data.get("email")
        if not email.endswith("@gmail.com"):
            raise forms.ValidationError("Only Gmail addresses ending with @gmail.com are allowed.")
        return email

    def clean_password2(self):
        password1 = self.cleaned_data.get('password1')
        password2 = self.cleaned_data.get('password2')

        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("The two password fields must match.")
        
        validate_password(password1)  # enforce password strength
        return password2




