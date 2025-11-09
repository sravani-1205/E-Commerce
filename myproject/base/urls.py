from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    path('cart/',views.cart,name ='cart'),
    path('addtocart/<int:id>',views.addtocart,name='addtocart'),
    path('contact/',views.contact,name='contact'),
    path('profile/',views.profile,name='profile'),
    path('description/<int:id>/',views.pdp,name='description'),
    path('removeitem/<int:id>',views.remove_item,name='removeitem'),
    path('checkout/', views.checkout, name="checkout"),
    path('search/',views.search_view,name='search'),
    path('userdetails/',views.user_details,name='userdetails'),
    path('thankyoupage/',views.thankyou,name='thankyou')
]
