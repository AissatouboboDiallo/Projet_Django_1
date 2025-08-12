from django.contrib.auth.forms import UserCreationForm
from django import forms
from django.contrib.auth.models import  User

class UserRegisterForm(UserCreationForm):
    email=forms.EmailField()

    def __init__(self, *args ,**kwargs ) -> None:
        super(UserRegisterForm,self).__init__(*args,**kwargs)
        self.fields['username'].widget.attrs['class']='form-control'
        self.fields['username'].widget.attrs['placeholder']='Your Username'
        self.fields['email'].widget.attrs['class']='form-control'
        self.fields['email'].widget.attrs['placeholder']='Your email'
        self.fields['password1'].widget.attrs['class']='form-control'
        self.fields['password1'].widget.attrs['placeholder']='Enter password '
        self.fields['password2'].widget.attrs['class']='form-control'
        self.fields['password2'].widget.attrs['placeholder']='Confirm password'

    class Meta:
        model = User
        fields = ('username','email','password1','password2')