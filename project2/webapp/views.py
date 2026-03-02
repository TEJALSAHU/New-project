from django.shortcuts import redirect, render,HttpResponse
from webapp. models import TableOne


# Create your views here.

def home(request):
    if request.method == 'POST':
        name = request.POST.get('var_name')
        mobile = request.POST.get('mobile')
        email = request.POST.get('email')
       
       #print(f"Name: {name}, Mobile: {mobile}, Email: {email}")
        TableOne.objects.create(name=name, mobile=mobile, email=email)  
        return redirect("/")
    #return HttpResponse("Hello, World!")
    return render(request, 'home.html')
