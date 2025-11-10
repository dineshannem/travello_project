from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def index(request):
    # return HttpResponse("<h1> Welcome to Calculator Home Page </h1>")
    return render(request, 'index.html',{'name':'abcabc'})

def addition(request):
    num1 = int(request.POST['num1'])
    num2 = int(request.POST['num2'])
    res = num1 + num2
    # return render(request, 'result.html', {'result': res})
    return HttpResponse(f"<h1> The result of the {num1} and {num2}   = {res} </h1>")
