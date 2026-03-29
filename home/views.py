from django.http import HttpResponse, JsonResponse
from django.shortcuts import render,redirect
# Create your views here.
def home(request):
    if not request.session.get('user_id'):
        return redirect('login')
    return render(request,"home.html")