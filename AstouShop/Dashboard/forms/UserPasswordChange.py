from django.contrib.auth.forms import PasswordChangeForm
from django import forms
from django.contrib.auth.models import  User

class UserPasswordChange(PasswordChangeForm):
    
    def __init__(self, *args ,**kwargs ) -> None:
        super(UserPasswordChange,self).__init__(*args,**kwargs)
        self.fields['old_password'].widget.attrs['class']='form-control'
        self.fields['old_password'].widget.attrs['placeholder']='Votre ancien mot de pass'
        self.fields['new_password1'].widget.attrs['class']='form-control'
        self.fields['new_password1'].widget.attrs['placeholder']='Enter le nouveau mot de pass '
        self.fields['new_password2'].widget.attrs['class']='form-control'
        self.fields['new_password2'].widget.attrs['placeholder']='Confirm password'

    class Meta:
        model = User
        fields = ('old_password','new_password1','new_password2')