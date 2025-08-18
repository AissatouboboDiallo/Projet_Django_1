from django.urls import path
from Shop.views.shop_index import index ,display_page, detailProduct, shop
from Shop.views import cart_view, compare_view, like_view, checkout_view, payment_view

app_name='shop'

urlpatterns = [
    # Shop

    path('', index , name='home'),
    path('page/<str:slug>', display_page , name='page'),
    path('produit/<str:slug>', detailProduct , name='detail_product'),
    path('shop', shop , name='shop-list'),

    # Cart

    path('cart', cart_view.cart_index , name='cart_index'),
    path('cart/add/<int:product_id>', cart_view.add_cart , name='add_cart'),
    path('cart/remove/<int:product_id>/<int:quantity>', cart_view.cart_remove , name='cart_remove'),

    # Compare
    path('compare', compare_view.compare_index , name='compare_index'),
    path('compare/add/<int:product_id>', compare_view.add_compare , name='add_compare'),
    path('compare/remove/<int:product_id>', compare_view.compare_remove , name='compare_remove'),

    # Like
    path('like', like_view.like_index , name='like_index'),
    path('like/add/<int:product_id>', like_view.add_like , name='add_like'),
    path('like/remove/<int:product_id>', like_view.like_remove , name='like_remove'),
    
    #Checkout 
    path('checkout', checkout_view.checkout_index, name="checkout_index") ,
    path('checkout/login', checkout_view.login_checkout, name="login_checkout") ,
    path('checkout/createOrder/<int:address_billing>/<int:address_shipping>', checkout_view.create_order, name="create_order") ,

    # Payment
    path('payment/create_payment/<str:order_id>', payment_view.index, name="create_payment") ,


]
