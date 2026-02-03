from django import forms
from django.contrib.auth.models import User

class SignupForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    role = forms.ChoiceField(choices=[('admin','Admin'), ('user','User')])

    class Meta:
        model = User
        fields = ['username', 'email', 'password']
