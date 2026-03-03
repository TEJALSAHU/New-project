from django.shortcuts import redirect, render,HttpResponse
from webapp. models import TableOne


# Create your views here.

def home(request):
    user_data = TableOne.objects.all()# select * from tableone
    if request.method == 'POST':
        name = request.POST.get('var_name')
        mobile = request.POST.get('mobile')
        email = request.POST.get('email')
       
       #FILES
        file = request.FILES.get('file')  
       #print(f"Name: {name}, Mobile: {mobile}, Email: {email}")
        TableOne.objects.create(name=name, mobile=mobile, email=email, file=file)  
        return redirect("/")
    
    #return HttpResponse("Hello, World!")
    #json -> {}
    #data_front={
     #  'data':user_data
    #}
 
    return render(request, 'home.html',{'data':user_data})


'''
data = [{},{},{}]
'''