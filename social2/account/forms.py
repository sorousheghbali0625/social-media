from django import forms
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
class UserRegisterForm(forms.Form):
    username = forms.CharField(widget=forms.TextInput(attrs={'placeholder': 'نام کاربری'}))
    email = forms.EmailField(widget=forms.TextInput(attrs={'placeholder': 'ایمیل'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder':'رمز عبور'}))


    def clean_email(self):
        email = self.cleaned_data['email']
        user = User.objects.filter(email=email)
        if user.exists():
            raise ValidationError('this email is already in use! please choose another.')
        return email


    def clean_username(self):
        username = self.cleaned_data['username']
        user = User.objects.filter(username=username)
        if user.exists():
            raise ValidationError('this username is already in use! please choose another.')
        return username



    def clean_password(self):
        password = self.cleaned_data['password']
        if len(password) < 8 and password == password.lower():
            raise ValidationError('''password must be at least 8
         characters long and contains atleast one uppercase letter''')
        return password



class UserLoginForm(forms.Form):
    username = forms.CharField(label='username or email', widget=forms.TextInput(attrs={'placeholder': 'نام کاربری یا ایمیل'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder':'رمز عبور'}))
