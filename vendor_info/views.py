from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from vendor_info.models import Vendor

from django.contrib.auth import authenticate, login, logout

from django.contrib.auth.models import User

# Create your views here.

def home(request):
    return render(request, 'index.html')

def add_vendor(request):

    if request.method =='POST':
        Vendor.objects.create(
            name = request.POST.get('name'),
            shop_type = request.POST.get('shop_type'),
            contact = request.POST.get('contact'),
            image = request.FILES.get('image'),
        )
        return redirect('all_vendors')

    return render(request, 'vendors/add_vendor.html')

def all_vendors(request):
    data = Vendor.objects.all()
    context={
        "vendors":data
    }
    return render(request, 'vendors/all_vendors.html', context)

def show_vendor(request, id):
    data = get_object_or_404(Vendor, id=id)
    context = {
        "vendor" : data
    }
    return render(request, 'vendors/show_vendor.html', context)

def signup(request):
    if request.method == "POST":
        User.objects.create_user(
            username= request.POST.get('username'),
            password= request.POST.get('password'),
            email= request.POST.get('email'),
        )
        return redirect('user_login')
    return render(request, 'auth/signup.html')

def user_login(request):
    if request.method =='POST':
        username= request.POST.get('username')
        password= request.POST.get('password')

        user = authenticate(request, username = username, password = password)

        if user:
            login(request, user)
            if user.is_superuser:
                return redirect('/admin/')
            else:
                return redirect('dashboard')
        else:
            return HttpResponse("invalid Username Or Password !!!")
    return render(request, 'auth/login.html')


def delete_vendor(request, id):
    data = get_object_or_404(Vendor, id=id)
    data.delete()
    
    return redirect('all_vendors')