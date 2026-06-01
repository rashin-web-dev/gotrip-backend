from rest_framework import serializers
from .models import Food, foodContent, foodType, FoodOrder, FoodLike


class foodContentSerializer(serializers.ModelSerializer):
    class Meta:
        model = foodContent
        fields = "__all__"

class FoodLikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = FoodLike
        fields = "__all__"

class FoodSerializer(serializers.ModelSerializer):
    food_content = foodContentSerializer( many=True)
    class Meta:
        model = Food
        fields = "__all__"

class foodTypeSerializer(serializers.ModelSerializer):
    foods_type = FoodSerializer( many=True)
    class Meta:
        model = foodType
        fields = "__all__"

class FoodOrderPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = FoodOrder
        fields = "__all__"
        
class FoodOrderSerializer(serializers.ModelSerializer):
    food = FoodSerializer(read_only=True)
    id = serializers.IntegerField(source='pk')

    class Meta:
        model = FoodOrder
        fields = "__all__"

    def create(self, validated_data):
        return FoodOrder.objects.create(**validated_data)





