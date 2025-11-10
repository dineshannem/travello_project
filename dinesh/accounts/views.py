from django.shortcuts import render,redirect
from django.http import HttpResponse

# Create your views here.
# def register(request):
#     # return HttpResponse(" Welcome to the  Registration Page ")
#     return render(request, 'register.html')
#     request.method=='POST'
from django.contrib.auth.models import User,auth
from django.contrib import messages
#  we can use the user model and authentication 
# def register(request):
#             if request.method == 'POST':
#                 first_name = request.POST['first_name']
#                 last_name = request.POST['last_name']
#                 username = request.POST['username']
#                 password1 = request.POST['password1']
#                 password2 = request.POST['password2']
#                 email = request.POST['email']

#                 #We need to save the data into model using this
#                 user = User.objects.create_user(username = username, password = password1, 
#                                                 email = email, first_name=first_name, last_name=last_name)
                
#                 #We can save data into database
#                 user.save()
#                 #we want to print message in console once the message is created
#                 print('User Created')
#                 #Once Submitted, we want to redirect the page againt o home page.
#                 return redirect('/')

#             else: 
#                 return render(request,'register.html')

# def register(request):
#                 if request.method == 'POST':
#                     first_name = request.POST['first_name']
#                     last_name = request.POST['last_name']
#                     username = request.POST['username']
#                     password1 = request.POST['password1']
#                     password2 = request.POST['password2']
#                     email = request.POST['email']

#                     if password1 == password2:
#                         if User.objects.filter(username=username).exists():
#                             print('Username taken')
#                         elif User.objects.filter(email=email).exists():
#                             print('email taken')
#                         else:
#                             user = User.objects.create_user(username = username, password = password1, 
#                                                         email = email, first_name=first_name, last_name=last_name)
#                             user.save()
#                             print('User Created')
#                         return redirect('/')
                
#                     else:
#                         print('Password Mismatch')
#                     return redirect('/')

#                 else: 
#                     return render(request,'register.html')


def register(request):
                if request.method == 'POST':
                    first_name = request.POST['first_name']
                    last_name = request.POST['last_name']
                    username = request.POST['username']
                    password1 = request.POST['password1']
                    password2 = request.POST['password2']
                    email = request.POST['email']

                    if password1 == password2:
                        if User.objects.filter(username=username).exists():
                            messages.info(request,'Usename  Already Taken')
                            return redirect('register')
                        elif User.objects.filter(email=email).exists():
                            messages.info(request,'Email Already Taken')
                            return redirect('register')
                        else:
                            user = User.objects.create_user(username = username, password = password1, 
                                                        email = email, first_name=first_name, last_name=last_name)
                            user.save()
                
                    else:
                        messages.info(request,'Password Mismatch')
                        return redirect('register')
                    return redirect('/')

                else: 
                    return render(request,'register.html')
                
def login(request):
            if request.method == 'POST':
                username = request.POST['username']
                password = request.POST['password']

                user = auth.authenticate(username=username,password=password)
                if user is not None:
                    auth.login(request,user)
                    return redirect('/')
                else:
                    messages.info(request,'Invalid Credentials')
                    return redirect('login')

            else:
                return render(request,'login.html')
def logout(request):
            auth.logout(request)
            return redirect('/')                