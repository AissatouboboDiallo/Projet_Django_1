from django.contrib.auth.forms import AuthenticationForm 
from django import forms
from django.contrib.auth.models import  User

class UserLoginForm(AuthenticationForm):

    def __init__(self, *args ,**kwargs ) -> None:
        super(UserLoginForm,self).__init__(*args,**kwargs)
        self.fields['username'].widget.attrs['class']='form-control'
        self.fields['username'].widget.attrs['placeholder']='Your Username'
        self.fields['password'].widget.attrs['class']='form-control'
        self.fields['password'].widget.attrs['placeholder']='Enter password '
        