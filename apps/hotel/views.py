import requests
from django.shortcuts import  render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .Serializers import HotelSerializer, GallerySerializer, ContactUsSerializer 
from .models import Hotel, Gallery
from rest_framework import viewsets # <--- new


class HotelAPI(APIView):
    def get(self, request):
        hotel = Hotel.objects.filter(is_active=True)
        ser_data = HotelSerializer(instance=hotel, many=True)
        return Response(data=ser_data.data)



def get_Hotel_data():
    api_url = "http://127.0.0.1:8000/hotel/"
    response = requests.get(api_url)
    print(response.json())
    return response.json()

def Index(request):     # to display lists information in template
    return render(request, 'hotel/index.html')

# ----------------------------------------------------------------------------------------------------
class GalleryAPI(APIView):
    def get(self, request):
        hotel = Gallery.objects.filter(is_active=True)
        ser_data = GallerySerializer(instance=hotel, many=True)
        return Response(data=ser_data.data)
# ----------------------------------------------------------------------------------------------------

class ContactUsAPI(APIView): 
    def post(self, request):
        ser_data = ContactUsSerializer(data=request.data)
        if ser_data.is_valid():
            ser_data.create(ser_data.validated_data)
            return Response({"message": "Thank you for your message!", "status": status.HTTP_201_CREATED}, status=status.HTTP_201_CREATED)
        return Response({"message": "Somthing wrong, please try again in another time", "status": status.HTTP_400_BAD_REQUEST, "error":ser_data.errors}, status=status.HTTP_400_BAD_REQUEST)