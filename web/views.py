from django.shortcuts import render,redirect
from django.contrib.auth import login,logout
from .forms import RegistrationForm,LoginForm,ReviewForm
def homepage(request):
        return render(request,'news/homehtml')
def registration(request):
                    forms = RegistrationForm(request.POST)
                    if request.method=='POST':
                            if request.is_valid()
                            forms.save()
                            return redirect('home')
                    else:
                            context = {'forms':forms}
                            return render(request,'user/reg.html',context)

