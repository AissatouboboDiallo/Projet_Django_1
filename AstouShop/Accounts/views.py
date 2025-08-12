from django.shortcuts import render, redirect
from Accounts.forms.UserRegisterForm import UserRegisterForm
from django.contrib import messages
from django.contrib.auth  import  authenticate, login, logout
from Accounts.forms.UserLoginForm import UserLoginForm



def signin(request):
    content={}
    content['form']=UserLoginForm()
    if request.method =='POST':
        content['form']=UserLoginForm(data=request.POST)
        if content['form'].is_valid():
            username=content['form'].cleaned_data['username']
            password=content['form'].cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user) # Connecte l'utilisateur 
                messages.success(request,"Vous êtes connectez ! ")
                return redirect('shop:home') 
            else:
                messages.error(request," Cet Utilisateur existe pas !")
        else:
            messages.error(request," Ce formulaire est invalide  !")

    return render(request,'accounts/signin.html',content)

def signup(request):
    content={}
    content['form']=UserRegisterForm()
    if  request.method =='POST':
        print(request.POST.get('agree_terms'))
        if  request.POST.get('agree_terms') == None:
            messages.error(request,"Veuillez acceptez les termes ! ")
            print("messages est normalement parti")
            return redirect("account:signup")
        content['form']=UserRegisterForm(request.POST)
        if content['form'].is_valid():
            content['form'].save()
            messages.success(request,"Votre compre utilisateur a été crée avec success !!! ")
            return redirect("account:signin")
        else:
            if content['form'].errors:
                print(content['form'].errors)
        
    return render(request,'accounts/signup.html',content)

def logout_user(request):
    logout(request)
    return redirect('account:signin')