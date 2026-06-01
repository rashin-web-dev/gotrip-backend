from rest_framework import serializers
from .models import Room, roomStyles, RoomReservation, roomGallery, roomRating, RoomLike
import datetime


class roomStylesSerializer(serializers.ModelSerializer):
    class Meta:
        model = roomStyles
        fields = "__all__"

class roomLikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomLike
        fields = "__all__"

class roomGallerySerializer(serializers.ModelSerializer):
    class Meta:
        model = roomGallery
        fields = "__all__"
    

class roomRatingSerializer(serializers.ModelSerializer):
    class Meta:
        model = roomRating
        fields = "__all__"

    def create(self, validated_data):
        return roomRating.objects.create(**validated_data)

    def validate(self, data):
        # Check if the user has already rated the room
        if  roomRating.objects.filter(user_liked=data['user_liked'], room=data['room']).exists():
            raise serializers.ValidationError({"message":"You have already rated this room!"})

        return data


class RoomSerializer(serializers.ModelSerializer):
    room_styles = roomStylesSerializer()
    room_gallery = roomGallerySerializer(many=True)
    class Meta:
        model = Room
        fields = "__all__"
# = RoomSerializer(read_only=True)

class RoomReservationGetSerializer(serializers.ModelSerializer):
    room = RoomSerializer(read_only=True)
    id = serializers.IntegerField(source='pk')

    class Meta:
        model = RoomReservation
        fields = "__all__"

class RoomReservationSerializer(serializers.ModelSerializer):
    room = serializers.PrimaryKeyRelatedField(queryset=Room.objects.all())
    class Meta:
        model = RoomReservation
        fields = "__all__"
        
    def create(self, validated_data):
        return RoomReservation.objects.create(**validated_data)


    def validate(self, data):
        reservation_rooms = RoomReservation.objects.all()
        for reserv in reservation_rooms:
            if reserv.room.id == data['room'].id:
                # if room.entry_date <= data['exit_date'] and room.exit_date >= data['entry_date']:
                if data['entry_date'] <= reserv.entry_date and data['exit_date'] >= reserv.exit_date or data['entry_date'] > reserv.entry_date and data['exit_date'] < reserv.exit_date :                
                    raise serializers.ValidationError("The room is already booked during this period!")
                # if room.room.id == data['room'].id:
                if (reserv.room.main_capacity + reserv.room.addition_capacity) < data['persons_number']:
                    raise serializers.ValidationError("The number of people exceeds the capacity of the room!")
        if data['exit_date'] < data['entry_date']:
            raise serializers.ValidationError("The Entry date cannot be greater Exit date!")
        if (data['exit_date'] - data['entry_date']).days <2 :
            raise serializers.ValidationError("Pray at least two nights!")
        if data['entry_date'] < datetime.date.today():
            raise serializers.ValidationError("The entry_date cannot be in the past!")
        return data

# ----------------------------------------------------------------------------------------------
class RoomReservationUpdateSerializer(serializers.ModelSerializer):
    room = serializers.PrimaryKeyRelatedField(queryset=Room.objects.all())
    class Meta:
        model = RoomReservation
        fields = "__all__"
        
    def create(self, validated_data):
        return RoomReservation.objects.create(**validated_data)


    def validate(self, data):
        reservation_rooms = RoomReservation.objects.all()
        for reserv in reservation_rooms:
            if reserv.room.id == data['room'].id:
                if (reserv.room.main_capacity + reserv.room.addition_capacity) < data['persons_number']:
                    raise serializers.ValidationError("The number of people exceeds the capacity of the room!")
                    
        if data['exit_date'] < data['entry_date']:
            raise serializers.ValidationError("The Entry date cannot be greater than the Exit date!")
        
        if (data['exit_date'] - data['entry_date']).days < 2:
            raise serializers.ValidationError("Please stay for at least two nights!")
        
        if data['entry_date'] < datetime.date.today():
            raise serializers.ValidationError("The entry_date cannot be in the past!")
        
        return data
    



        
        

    