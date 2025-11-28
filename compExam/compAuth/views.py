from django.shortcuts import render

# Create your views here.
def loginView(request):
    return render(request,'login.html')

def signUpView(request):
    return render(request,'signup.html')
