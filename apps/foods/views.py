from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .Serializers import FoodSerializer, foodTypeSerializer, FoodOrderSerializer, FoodLikeSerializer, FoodOrderPostSerializer
from .models import Food, foodType, FoodOrder, FoodLike
from rest_framework.decorators import api_view
from django.views.decorators.csrf import csrf_exempt
class FoodsAPI(APIView):
    def get(self, request):
        foods = Food.objects.filter(is_active=True)
        ser_data = FoodSerializer(instance=foods, many=True)
        return Response(data=ser_data.data)



class FoodTypesAPI(APIView):
    def get(self, request):
        food_types = foodType.objects.filter(is_active=True)
        ser_data = foodTypeSerializer(instance=food_types, many=True)
        return Response(data=ser_data.data)


@api_view(['GET', 'POST'])
def OrderAPI(request):
    if request.method == 'GET':
        foodOrder = FoodOrder.objects.all()
        serializer = FoodOrderSerializer(foodOrder, many=True)
        return Response(serializer.data)
    elif request.method == 'POST':
        ser_data = FoodOrderPostSerializer(data=request.data)
        if ser_data.is_valid():
            ser_data.create(ser_data.validated_data)
            return Response({"message": "Successfully Order!", "status": status.HTTP_201_CREATED}, status=status.HTTP_201_CREATED)
        return Response({"message": ser_data.errors, "status": status.HTTP_400_BAD_REQUEST}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['PUT'])
def UpdateOrderAPI(request, id):
    try:
        foodOrder = FoodOrder.objects.get(id=id)
    except FoodOrder.DoesNotExist:
        return Response({"message": 'Food Order not found!', "status": status.HTTP_404_NOT_FOUND}, status=status.HTTP_404_NOT_FOUND)
    ser_data = FoodOrderSerializer(foodOrder, data=request.data)
    if ser_data.is_valid():
        ser_data.save()
        return Response({"message": 'Successfully Update', "status": status.HTTP_200_OK}, status=status.HTTP_200_OK)
    return Response({"message": ser_data.errors, "status": status.HTTP_400_BAD_REQUEST}, status=status.HTTP_400_BAD_REQUEST)

@csrf_exempt
@api_view(['DELETE'])
def DeleteOrder(request, id):
    try:
        foodOrder = FoodOrder.objects.get(id=id)
        foodOrder.delete()
        return Response({"message": 'Food order deleted successfully', "status": status.HTTP_200_OK}, status=status.HTTP_200_OK)        
    except foodOrder.DoesNotExist:
        return Response({"message": 'Food order not found!', "status": status.HTTP_404_NOT_FOUND}, status=status.HTTP_404_NOT_FOUND)

class FoodLikeAPI(APIView):
        def get(self, request):
            food_likes = FoodLike.objects.all()
            ser_food_likes = FoodLikeSerializer(instance=food_likes, many=True)
            
            return Response(data=ser_food_likes.data)
        def post(self, request):
            ser_data = FoodLikeSerializer(data=request.POST)
            if ser_data.is_valid():
                ser_data.save()
                return Response({"message":"this food added to your favorites "}, status=status.HTTP_201_CREATED) 
            return Response(ser_data.errors, status=status.HTTP_400_BAD_REQUEST)

@csrf_exempt
@api_view(['DELETE'])
def DeleteFoodLike(request, id):
    try:
        foodLike = FoodLike.objects.get(id=id)
        foodLike.delete()
        return Response({"message": 'Food Like deleted successfully', "status": status.HTTP_200_OK}, status=status.HTTP_200_OK)        
    except FoodLike.DoesNotExist:
        return Response({"message": 'Food Like not found!', "status": status.HTTP_404_NOT_FOUND}, status=status.HTTP_404_NOT_FOUND)