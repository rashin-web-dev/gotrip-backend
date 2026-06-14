from .models import CustomUser
import utils
from django.contrib.auth import authenticate, login, logout
from datetime import datetime
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .Serializers import UserCreateSerializer, UserLoginSerializer, UserVerifySerializer,RememberPasswordSerializer, UserSerializer, UserPasswordSerializer
from django.forms.models import model_to_dict
from apps.foods.Serializers import FoodOrderSerializer
from apps.rooms.Serializers import RoomReservationGetSerializer
from apps.foods.models import FoodOrder
from apps.rooms.models import RoomReservation
from rest_framework.decorators import api_view

# apps/accounts/views_health.py

from django.http import JsonResponse
from django.db import connection
from django.conf import settings


def health(request):
    
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT NOW();")
            db_time = cursor.fetchone()[0]

        return JsonResponse({
            "status": "healthy",
            "database": "ok",
            "db_time": str(db_time),
            "debug": settings.DEBUG,
            "time": datetime.utcnow().isoformat()
        })

    except Exception as e:
        return JsonResponse({
            "status": "unhealthy",
            "error": str(e)
        }, status=500)







from django.conf import settings
from django.core.mail import send_mail
from http.client import HTTPException
from django.forms.models import model_to_dict

def sendEmail(subject, message, recipient_list):
    email_from = settings.EMAIL_HOST_USER
    try:
        send_mail(subject, message, email_from, recipient_list)
    except HTTPException as e:
        print('There was an error sending an email: ', e) 








class RegisterUserAPI(APIView):
    def post(self, request):
        ser_data = UserCreateSerializer(data=request.POST)
        if ser_data.is_valid():
            ser_data.create(request, ser_data.validated_data)
            return Response("َActive code is send to you", status=status.HTTP_201_CREATED) 
        return Response(ser_data.errors, status=status.HTTP_400_BAD_REQUEST)


# ******************************************************************************************************
class VerifyAPI( APIView):
    def post(self, request):
        ser_data = UserVerifySerializer(data=request.POST)

        if ser_data.is_valid():
            user_session = request.session['user_session']
            if ser_data.data['active_code'] == user_session['active_code']:
                user = CustomUser.objects.get(mobile_number = user_session['mobile_number'] )
                if user_session['remember_password'] == False:
                    user.is_active = True
                    user.active_code = utils.create_random_code(5)
                    user.save()
                    return Response("You are register", status=status.HTTP_201_CREATED) 
                return Response("", status=status.HTTP_201_CREATED) 

            return Response("Code is incorrect", status=status.HTTP_400_BAD_REQUEST) 
        return Response(ser_data.errors, status=status.HTTP_400_BAD_REQUEST)

# ******************************************************************************************************
#---------------------------------------------------------------------------------------------
class LoginUserAPI(APIView):  #no
    def post(self, request):
        ser_data = UserLoginSerializer(data=request.POST)
        if ser_data.is_valid():
            user = authenticate(username=ser_data.data['mobile_number'], password=ser_data.data['password'])
            if user:
                login(request, user) 
                return Response({"message": "You are login", "user": model_to_dict(user), "status":status.HTTP_201_CREATED}, status=status.HTTP_201_CREATED) 
            return Response({"message":"Password incorrect!", "status":status.HTTP_400_BAD_REQUEST}, status=status.HTTP_400_BAD_REQUEST)


        return Response({"message":"data incorrect!", "status":status.HTTP_400_BAD_REQUEST}, status=status.HTTP_400_BAD_REQUEST)

# ----------------------------------------------------------------------------
class LogoutUserAPI(APIView):   #no
    def get(self, request, *args, **kwargs):
        logout(request)
        return Response("You are logout", status=status.HTTP_201_CREATED) 

# ----------------------------------------------------------------------------
@api_view(['PUT'])
def UpdateUserAPI(request, id):
    try:
        User = CustomUser.objects.get(id=id)
    except CustomUser.DoesNotExist:
        return Response({"message": 'User not found!', "status": status.HTTP_404_NOT_FOUND}, status=status.HTTP_404_NOT_FOUND)
    ser_data = UserSerializer(User, data=request.data)
    if ser_data.is_valid():
        ser_data.save()
        return Response({"message": 'Successfully Update', "status": status.HTTP_200_OK,"user": ser_data.data}, status=status.HTTP_200_OK)
    return Response({"message": ser_data.errors, "status": status.HTTP_400_BAD_REQUEST}, status=status.HTTP_400_BAD_REQUEST)


# ******************************************************************************************************
@api_view(['PUT'])
def ChangePasswordAPI( request, id):
    try:
        user = CustomUser.objects.get(id=id)
    except CustomUser.DoesNotExist:
        return Response({"message": 'User not found!', "status": status.HTTP_404_NOT_FOUND}, status=status.HTTP_404_NOT_FOUND)
    ser_data = UserPasswordSerializer(data=request.data)

    if ser_data.is_valid():
        user.set_password(ser_data.data['password'])
        user.active_code = utils.create_random_code(5)
        user.save()
        return Response("Your password has been successfully changed", status=status.HTTP_201_CREATED) 
    return Response(ser_data.errors, status=status.HTTP_400_BAD_REQUEST)

# ******************************************************************************************************
class RememberPasswordAPI(APIView):
    def post(self, request):
        ser_data = RememberPasswordSerializer(data=request.POST)
        if ser_data.is_valid():
            user = CustomUser.objects.get(mobile_number=ser_data.validated_data['mobile_number'])
            active_code = utils.create_random_code(5)
            user.active_code = active_code
            user.save()
            sendEmail('Active Code', str(active_code), [user.email, ])




            request.session['user_session'] = {
                'active_code': str(active_code),
                'mobile_number': user.mobile_number,
                'remember_password': True
            }
            user_session = request.session['user_session']

            return Response({"message": "Active code is send to your email!", "status": status.HTTP_201_CREATED, 'user':model_to_dict(user)}, status=status.HTTP_201_CREATED)

        return Response(ser_data.errors, status=status.HTTP_400_BAD_REQUEST)


# ******************************************************************************************************


class UserCartAPI(APIView):
    def get(self, request,id):
        User = CustomUser.objects.get(id=id)
        orders = FoodOrder.objects.filter(Client=id)
        reservations = RoomReservation.objects.filter( reservatore=id)
        reservations_ser_data = RoomReservationGetSerializer(instance=reservations, many=True )
        order_ser_data = FoodOrderSerializer(instance=orders, many=True)
        User_ser_data = UserSerializer(instance=User)
        order_data_list = list(order_ser_data.data)
        reserv_data_list = list(reservations_ser_data.data)


        for order in order_data_list:
            numbers = order['foods_number']
            price = order['food']['price']
            total_price = numbers * price
            order['total_price'] = total_price

        for reserv in reserv_data_list:
            add_percentage = reserv['room']['add_percentage']
            main_capacity = reserv['room']['main_capacity']
            # addition_capacity = reserv['room']['addition_capacity']
            persons_number = reserv['persons_number']

            room_price = reserv['room']['price']
            entry_date_str = reserv['entry_date']
            exit_date_str = reserv['exit_date']
            entry_date = datetime.strptime(entry_date_str, '%Y-%m-%d').date()
            exit_date = datetime.strptime(exit_date_str, '%Y-%m-%d').date()
            days = (exit_date - entry_date).days
            if datetime.now().day > entry_date.day:
                reserv['expire'] = True
            else:
                reserv['expire'] = False
                
            if persons_number > main_capacity:
                add_person = persons_number - main_capacity
                add_persentage_price = add_person*add_percentage
                room_add_price = room_price + ((room_price*add_persentage_price)/100 )
                # به ازای هر فرد افزوده ظرفیت درصد روزانه افزایش میابد
                total_price = room_add_price * days
            else:
                total_price = room_price * days

            reserv['total_price'] = total_price
            reserv['days'] = days
    
        context={
            'orders': order_ser_data.data,
            'reservations': reservations_ser_data.data,
            'User': User_ser_data.data
        }

        return Response(data=context)





