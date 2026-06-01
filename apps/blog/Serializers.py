from rest_framework import serializers
from .models import Article, Advertising, articleGroup


class articleGroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = articleGroup
        fields = "__all__"

class ArticleSerializer(serializers.ModelSerializer):
    group_title = articleGroupSerializer()
    class Meta:
        model = Article
        fields = "__all__"

class AdvertisingSerializer(serializers.ModelSerializer):
    class Meta:

        model = Advertising
        fields = "__all__"