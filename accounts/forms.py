from django import forms
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User


class RegisterForm(forms.Form):
    username = forms.CharField(max_length=20)
    password = forms.CharField(max_length=20, widget=forms.PasswordInput)
    email = forms.EmailField()

    def clean_username(self):
        uname = self.cleaned_data['username']

        if len(uname) < 5:
            raise ValidationError('Username should have at least 5 characters')

        if User.objects.filter(username=uname).exists():
            raise ValidationError('Username already exists')

        return uname


class LoginForm(forms.Form):
    username = forms.CharField(max_length=20)
    password = forms.CharField(max_length=20, widget=forms.PasswordInput)