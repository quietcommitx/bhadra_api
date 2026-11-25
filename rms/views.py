from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import *
from .serializers import CategorySerializer
# Create your views here.
# Class based
# APIView
from rest_framework.views import APIView

class CategoryView(APIView):
   def get(self, request):
      queryset = Category.objects.all()
      serializer = CategorySerializer(queryset, many=True) # serialization: convert queryset, model instance into json
      return Response(serializer.data)
   
   def post(self, request):
      serializer = CategorySerializer(data = request.data)    # deserialization: convert json format into queryset / model instance
      serializer.is_valid(raise_exception=True)
      serializer.save()
      return Response(serializer.data)

class CategoryDetailView(APIView):
   def get(self, request, id):
      category = Category.objects.get(id = id)
      serializer = CategorySerializer(category)
      return Response(serializer.data)
   
   # put, delete


# function based

# @api_view(['GET', 'POST'])
# def category(request):
#    if request.method == 'GET':
#       queryset = Category.objects.all() # { id: 1, name = "category"}
#       serializer = CategorySerializer(queryset, many=True) # serialization: convert queryset, model instance into json
#       return Response(serializer.data)
#    elif request.method == 'POST':
#       serializer = CategorySerializer(data = request.data)    # deserialization: convert json format into queryset / model instance
#       serializer.is_valid(raise_exception=True)
#       serializer.save()
#       return Response(serializer.data)
# # table, inventory, review -> function, serializer, url

# @api_view(['GET','PUT', 'DELETE'])
# def category_detail(request, id):
#    category = Category.objects.get(id = id)
#    if request.method == 'GET':
#       serializer = CategorySerializer(category)
#       return Response(serializer.data)
   
#    elif request.method == 'PUT':
#       serializer = CategorySerializer(category, data = request.data)    # deserialization: convert json format into queryset / model instance
#       serializer.is_valid(raise_exception=True)
#       serializer.save()
#       return Response(serializer.data)
   
#    elif request.method == 'DELETE':
#       items = OrderItem.objects.filter(menu__category = category).count()
#       if items > 0:
#          return Response({"message":"This category can not be deleted. Being refered to menu that exists in Order."})
#       category.delete()
#       return Response({"message": "Data has been deleted."})
