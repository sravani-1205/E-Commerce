from django.shortcuts import render,redirect
from .models import Product,Cart,Address
from django.contrib.auth.decorators import login_required
from django.db.models import Q

# Create your views here.
def home(request):
    all_products = Product.objects.all()
    return render(request,'index.html',{'all_products':all_products})

@login_required(login_url="login")
def cart(request): 
    if request.user.is_authenticated:
        cart_products=Cart.objects.filter(host = request.user)
        count = Cart.objects.filter(host = request.user).count()
    return render(request, 'cart.html',{"cart_products":cart_products, 'count':count})

def addtocart(request, id):
    p = Product.objects.get(id=id)
    try:
        x = Cart.objects.get(host = request.user, name = p.name)
        x.quantity +=1
        x.total_price += p.price
        x.save()

    except:
        cart_obj =Cart.objects.create(name=p.name,price=p.price,desc=p.desc,image=p.image,total_price=p.price,host=request.user)
        cart_obj.save()
    return redirect('cart')

def contact(request):
    return render(request,'contact.html')

def profile(request):
    return render(request,'profile.html')

def pdp(request,id):
    product = Product.objects.get(id=id)
    return render(request,'description.html',{'product':product})

def remove_item(request,id):
    item = Cart.objects.get(host = request.user, id=id)
    item.delete()
    return redirect('cart')

def user_details(request):
    if request.user.is_authenticated:
        if request.method =="POST":
            deliverytype=request.POST['deliveryOption']
            addresstype=request.POST['addressType']
            firstname=request.POST['fn']
            lastname=request.POST['ln']
            deliveryaddress=request.POST['address']
            email=request.POST['email']
            phonenumber=request.POST['phone']
            Address.objects.create(deliverytype=deliverytype,addresstype=addresstype,firstname=firstname,lastname=lastname,deliveryaddress=deliveryaddress,email=email,phonenumber=phonenumber,host=request.user) 
            return redirect('thankyou')
    return render(request,'checkout.html')

def checkout(request) :
    cart_products =Cart.objects.filter(host=request.user)
    subtotal = 0
    total_quantity = 0
    for i in cart_products :
        subtotal += i.total_price
        total_quantity +=i.quantity
    return render(request,'checkout.html', {"cart_products":cart_products,"subtotal":subtotal,"total_quantity":total_quantity})

def search_view(request):
    query = request.GET.get('search')
    result = Product.objects.filter(
    Q(name__icontains=query)|
    Q(desc__icontains=query))

    no_result = result.count() == 0
    return render(request,'index.html',{'result':result,'no_result':no_result})


# def search_view(request):
#     query = request.GET.get('search')
#     result = Product.objects.filter(
#             Q(name__icontains=query) | Q(desc__icontains=query)
#         )
#     if len(result) == 0:
#         global bool
#         bool = True
#     return render(request,"index.html",{"result":result,"bool":bool})


def thankyou(request):
    address_of_user = Address.objects.filter(host = request.user).order_by('-id').first()
    return render(request,'thankyoupage.html',{'address_of_user':address_of_user})