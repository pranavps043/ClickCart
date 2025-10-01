from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import CustomUser

# Signup form with email only
class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ['email']

# Login form using email
class CustomAuthenticationForm(AuthenticationForm):
    username = forms.EmailField(label="Email")
