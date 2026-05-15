from django import forms

class loginForm(forms.Form):
    name = forms.CharField(help_text='Enter yr name', max_length=100)
    password = forms.CharField(help_text='Enter yr password', max_length=100)

class RegisterForm(forms.Form):
    name = forms.CharField(help_text='Enter yr name', max_length=100)
    password = forms.CharField(help_text='Enter yr password', max_length=100)
    checkPassword = forms.CharField(help_text='Enter yr password again', max_length=100)
