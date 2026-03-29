from django.shortcuts import render,redirect
from .models import FeedBack
# Create your views here.
def contactUs(request):
    if not request.session.get('user_id'):
        return redirect('login')
    if request.method == "POST":
        email = request.POST.get("email")
        message = request.POST.get("message")
        feedback = FeedBack.objects.create(email=email, message=message)
        return render(request, "contact-us.html", {'msg':f"Feedback from {feedback.email} was created successfully!"})
    
    return render(request, "contact-us.html")