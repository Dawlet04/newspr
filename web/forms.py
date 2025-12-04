from django import forms
from django.contrib.auth.forms import AuthenticationForm,UserCreationForm,UserChangeForm
from django.contrib.auth.models import User
from .models import Comments
class RegistrationForm(UserCreationForm):
                    class Meta:
                            model = User
                            fields = ['username','password1','password2']
class LoginForm(AuthenticationForm):
        class Meta:
                model=User
                fields = ['username','password']
class ReviewForm(forms.ModelForm):
        class Meta:
                model = Comments
                fields = ['text']

