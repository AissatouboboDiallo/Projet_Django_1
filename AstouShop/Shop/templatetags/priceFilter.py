from django import template
from django.template.defaultfilters import stringfilter

register= template.Library() # à inclure forcement pour que django sache que c'est un filtre personnalisé 

@register.filter(name='formater_prix')  # enregistre le filtre 
@stringfilter  # convertie value en string  
def formater_prix(value):
    try:
        value= float(value)
        return '{:.2f} $'.format(value)
    except:
        return value
    
@register.filter(name='pourcentage_prix')  # enregistre le filtre 

def pourcentage_prix(product):
    try:
        solde_price = float(product.solde_price)
        regular_price = float(product.regular_price)

        pourcentage = ((regular_price - solde_price)/regular_price)*100

        return f"{int(pourcentage)} % Off"
    except:
        return f"{0} % Off"