from django.shortcuts import render
from .models import Destination
# Create your views here.
def index1(request):
#     dest1 = Destination()
#     dest1.img = "destination_1.jpg"
#     dest1.name = "Mumbai"
#     dest1.desc = "The city that never sleeps"
#     dest1.price = 750
#     dest1.offer = False

#     dest2 = Destination()
#     dest2.img = "destination_2.jpg"
#     dest2.name = "Hyderabad"
#     dest2.desc = "City of Pearls"
#     dest2.price = 600
#     dest2.offer = True

#     dest3 = Destination()
#     dest3.img = "destination_3.jpg"
#     dest3.name = "Chennai"
#     dest3.desc = "The Gateway to South India"
#     dest3.price = 700
#     dest3.offer = False

#     dest4 = Destination()
#     dest4.img = "destination_4.jpg"
#     dest4.name = "Kolkata"
#     dest4.desc = "The City of Joy"
#     dest4.price = 650
#     dest4.offer = True
    

    

#     dests = [dest1, dest2, dest3,dest4]
#     # return render(request, 'index.html',{'dest1': dest1,'dest2':dest2,'dest3':dest3})
    dests = Destination.objects.all()
    return render(request, 'index1.html',{'dests': dests})