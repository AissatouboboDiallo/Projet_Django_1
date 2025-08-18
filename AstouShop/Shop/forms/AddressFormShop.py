from django import forms
from Dashboard.models.Address import Address

class AddressFormShop(forms.ModelForm):
    
    ADDRESSES_CHOICES = [('billing', 'Billing'), ('shipping', 'Shipping'), ]
    type = forms.ChoiceField(choices= ADDRESSES_CHOICES ,
                             widget=forms.Select(attrs={'class': 'form-control custom-text-input'})
                            )
    email= forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control custom-text-input'}) , required=False)
    class Meta:
        model = Address
        fields = ('email','name', 'full_name', 'street', 'city', 'state', 'type', 'code_postal', 'more_details')

        widgets = {
            'name' : forms.TextInput(attrs={'class': 'form-control custom-text-input'}),
            'full_name' : forms.TextInput(attrs={'class': 'form-control custom-text-input'}),
            'street' : forms.TextInput(attrs={'class': 'form-control custom-text-input'}),
            'city' : forms.TextInput(attrs={'class': 'form-control custom-text-input'}),
            'state' : forms.TextInput(attrs={'class': 'form-control custom-text-input'}),
            'code_postal' : forms.TextInput(attrs={'class': 'form-control custom-text-input'}),
            'more_details' : forms.Textarea(attrs={'class': 'form-control custom-textarea'}),
            
        }
