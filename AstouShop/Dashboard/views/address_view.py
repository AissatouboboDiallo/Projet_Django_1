from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from Dashboard.models.Address import Address
from Dashboard.forms.AddressForm import AddressForm

@login_required
def address(request):
    content={}
    user=request.user
    
    # content['addresses']=Address.objects.filter(author=user.id)
    content['addresses']=user.addresses.all()
    content['page'] = 'address'
    content['form_address']=AddressForm()
    if request.method =="POST":
        content['form_address']=AddressForm(request.POST)
        if content['form_address'].is_valid():
            address= content['form_address'].save(commit=False)
            address.author=user
            address.save()
            messages.success(request, " Adresse ajouté avec success ! ")
        else:
            if content['form_address'].errors:
                print(content['form_address'].errors)
    return render(request, 'dashboard/index.html', content )

@login_required
def edit_address(request, id):
    content={}
    user=request.user
    content['addresses']=user.addresses.all()
    content['address']=get_object_or_404(Address, id=id)
    content['page'] = 'address'
    content['form_edit_address']=AddressForm(instance=content['address'])
    if request.method =="POST":
        content['form_edit_address']=AddressForm(request.POST, instance=content['address'])
        if content['form_edit_address'].is_valid():            
            content['form_edit_address'].save()
            messages.success(request, " Adresse Modifié avec success ! ")
            return redirect ('dashboard:address')
        else:
            if content['form_edit_address'].errors:
                print(content['form_edit_address'].errors)
    return render(request, 'dashboard/index.html', content )

def delete_address(request,id):
    content={}
    content['address']=get_object_or_404(Address, id=id)
    if request.method =="POST":
        if request.POST.get('_method')=="Delete":
          content['address'].delete()
          messages.success(request, " Adresse Supprimée avec success ! ")
          return redirect ('dashboard:address')
    
    return render(request,{})