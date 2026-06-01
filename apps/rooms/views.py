from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .Serializers import RoomSerializer, RoomReservationSerializer, roomRatingSerializer, roomLikeSerializer, RoomReservationUpdateSerializer
from .models import Room, roomRating, RoomLike
from .models import RoomReservation
from datetime import datetime 
from rest_framework.decorators import api_view
from django.views.decorators.csrf import csrf_exempt


class DateConverter:                    # use for send data to url as params for example
    regex = '\d{4}-\d{1,2}-\d{1,2}'     # http://127.0.0.1:8000/roomsAPI/room/2/2023-08-29
    format = '%Y-%m-%d'

    def to_python(self, value):
        return datetime.strptime(value, self.format).date()

    def to_url(self, value):
        return value.strftime(self.format)
# -----------------------------------------------------------------------------------------------

class RoomsAPI(APIView):
    def get(self, request):
        rooms = Room.objects.filter(is_active=True)
        room_rating = roomRating.objects.all()
        room_likes = RoomLike.objects.all()
        ser_room_rating = roomRatingSerializer(instance=room_rating, many=True)
        ser_room_likes = roomLikeSerializer(instance=room_likes, many=True)
        ser_data = RoomSerializer(instance=rooms, many=True)
        context = {
            "ser_data":ser_data.data,
            "ser_room_rating":ser_room_rating.data,
            "ser_room_likes":ser_room_likes.data
        }
        return Response(data=context)
    def post(self, request):
        ser_data = roomRatingSerializer(data=request.POST)
        if ser_data.is_valid():
            ser_data.save()
            return Response({"message":"Thank you for rating"}, status=status.HTTP_201_CREATED) 
        return Response(ser_data.errors, status=status.HTTP_400_BAD_REQUEST)

# -----------------------------------------------------------------------------------------------
class CheckRoom(APIView):       # checke if room exist and available in certain time
    def get(self, request, room_id, mydate):
        reservation = RoomReservation.objects.filter(room_id=room_id)
        Date = DateConverter()
        try:
            room = Room.objects.get(id=room_id)  
            ser_data = RoomSerializer(instance=room) 
            for i in reservation: 
                entry_dates = datetime.strptime(Date.to_url(i.entry_date), '%Y-%m-%d').date()
                exit_dates = datetime.strptime(Date.to_url(i.exit_date), '%Y-%m-%d').date() 
                if ser_data.data['is_available'] == False and entry_dates < mydate < exit_dates :                                  
                    return Response("The desired room is currently not available.", status=status.HTTP_406_NOT_ACCEPTABLE)    
            # ser_data.data['is_available'] == False
            return Response(data=ser_data.data) 
        except:
            return Response("not found", status=status.HTTP_404_NOT_FOUND)

# -----------------------------------------------------------------------------------------------


@api_view(['GET', 'POST'])
def ReservationAPI(request):
    if request.method == 'GET':
        roomReservation = RoomReservation.objects.all()
        serializer = RoomReservationSerializer(roomReservation, many=True)
        return Response(serializer.data)
    elif request.method == 'POST':
        ser_data = RoomReservationSerializer(data=request.data)
        if ser_data.is_valid():
            ser_data.create(ser_data.validated_data)
            return Response({"message": "Successfully Reservation!", "status": status.HTTP_201_CREATED}, status=status.HTTP_201_CREATED)
        return Response({"message": ser_data.errors, "status": status.HTTP_400_BAD_REQUEST}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['PUT'])
def UpdateReservationAPI(request, id):
    try:
        roomReservation = RoomReservation.objects.get(id=id)
    except RoomReservation.DoesNotExist:
        return Response({"message": 'Room Reservation not found!', "status": status.HTTP_404_NOT_FOUND}, status=status.HTTP_404_NOT_FOUND)
    ser_data = RoomReservationUpdateSerializer(roomReservation, data=request.data)
    if ser_data.is_valid():
        ser_data.save()
        return Response({"message": 'Successfully Update', "status": status.HTTP_200_OK}, status=status.HTTP_200_OK)
    return Response({"message": ser_data.errors, "status": status.HTTP_400_BAD_REQUEST}, status=status.HTTP_400_BAD_REQUEST)






@csrf_exempt
@api_view(['DELETE'])
def DeleteReservation(request, id):
    try:
        reservation = RoomReservation.objects.get(id=id)
        reservation.delete()
        return Response({"message": 'Reservation deleted successfully', "status": status.HTTP_200_OK}, status=status.HTTP_200_OK)        
    except RoomReservation.DoesNotExist:
        return Response({"message": 'Room Reservation not found!', "status": status.HTTP_404_NOT_FOUND}, status=status.HTTP_404_NOT_FOUND)


class RoomLikeAPI(APIView):
        def post(self, request):
            ser_data = roomLikeSerializer(data=request.POST)
            if ser_data.is_valid():
                ser_data.save()
                return Response({"message":"this room added to your favorites "}, status=status.HTTP_201_CREATED) 
            return Response(ser_data.errors, status=status.HTTP_400_BAD_REQUEST)

@csrf_exempt
@api_view(['DELETE'])
def DeleteRoomLike(request, id):
    try:
        roomLike = RoomLike.objects.get(id=id)
        roomLike.delete()
        return Response({"message": 'RoomLike deleted successfully', "status": status.HTTP_200_OK}, status=status.HTTP_200_OK)        
    except RoomLike.DoesNotExist:
        return Response({"message": 'Room RoomLike not found!', "status": status.HTTP_404_NOT_FOUND}, status=status.HTTP_404_NOT_FOUND)