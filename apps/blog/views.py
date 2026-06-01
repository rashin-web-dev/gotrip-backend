from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Article, Advertising
from .Serializers import AdvertisingSerializer, ArticleSerializer



class ArticleAPI(APIView):
    def get(self, request):
        articles = Article.objects.filter(is_active=True)
        ser_data = ArticleSerializer(instance=articles, many=True)
        return Response(data=ser_data.data)

class AdvertisingAPI(APIView):
    def get(self, request):
        advertising = Advertising.objects.filter(is_active=True)
        ser_data = AdvertisingSerializer(instance=advertising, many=True)
        return Response(data=ser_data.data)
