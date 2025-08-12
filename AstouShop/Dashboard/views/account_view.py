from django.shortcuts import render,get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from Dashboard.forms.AccountUserForm import AccountUserForm
from django.contrib.auth.models import User
from django.contrib import messages

# pour le changement de mot de pass 

from Dashboard.forms.UserPasswordChange import UserPasswordChange
from django.contrib.auth import update_session_auth_hash


@login_required 
def account(request):
    content={}
    user=request.user
    content['account_user']=get_object_or_404(User,id=user.id)
    content['account_form']=AccountUserForm(instance=content['account_user'])
    
    # ENVOIE DU FORMULAIRE     
    if request.method == 'POST':
        content['account_form']=AccountUserForm( request.POST,instance=content['account_user'])    
        if content['account_form'].is_valid():
            content['account_form'].save()
            messages.success(request, "Vos informations ont été modifié avec success ! ")
        else:
            print(content['account_form'].errors)
    content['page'] = 'account-detail'
    return render(request, 'dashboard/index.html', content )

def mot_pass_changer(request):
    if request.method == 'POST':
        form = UserPasswordChange(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)  # pour ne pas déconnecter l'utilisateur
            messages.success(request, "Mot de passe changé avec succès.")
            return redirect('dashboard:account')
    else:
        form = UserPasswordChange(request.user)
    return render(request, 'dashboard/index.html', {'form_edit': form, 'page': 'account-detail'})