from django.urls import path
from Dashboard.views import dashboard_view
from Dashboard.views import address_view
from Dashboard.views import account_view

app_name='dashboard'
urlpatterns = [
    #index
    path('', dashboard_view.index, name='index'),
    
    #address
    path('address/', address_view.address, name='address'),
    path('address/edit/<int:id>/', address_view.edit_address, name='edit_address'),
    path('address/delete/<int:id>/', address_view.delete_address, name='delete_address'),
    
    #account
    path('account/', account_view.account, name='account'),
    path('account/edit_password', account_view.mot_pass_changer, name="mot_pass_changer")

]
