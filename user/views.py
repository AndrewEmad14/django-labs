from django.shortcuts import render,redirect
from .models import User
from django.contrib.auth.hashers import make_password, check_password
# Create your views here.
def login(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')
     
        try:
            user = User.objects.get(email=email)

            if check_password(password,user.password):
                request.session['user_id'] = user.id
                request.session['username'] = user.name
                return redirect('home')
            else:
                return render(request, 'login.html', {'msg': 'Wrong password', 'status': 'fail'})
        except User.DoesNotExist:
            return render(request, 'login.html', {'msg': 'User not found', 'status': 'fail'})
    else:
        return render(request,"login.html")

def logout(request):
    request.session.flush()
    return redirect('login')


def register(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        website = request.POST.get('website',None)
        gender = request.POST.get('gender')
        user = User.objects.create(name=name,email=email,password=make_password(password),website=website,gender=gender)
        return redirect('login')
    return render(request,"register.html")