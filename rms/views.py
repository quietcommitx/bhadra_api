from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import *
from .serializers import *
from rest_framework.pagination import PageNumberPagination, LimitOffsetPagination
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly

# Create your views here.
# Class based
# ModelViewSet:

from rest_framework.viewsets import ModelViewSet, ReadOnlyModelViewSet
class CategoryModelViewset(ModelViewSet):
   queryset = Category.objects.all()
   serializer_class = CategorySerializer
   permission_classes = [IsAuthenticatedOrReadOnly]
   
   def destroy(self, request, *args, **kwargs):
      category = self.get_object()
      items = OrderItem.objects.filter(menu__category = category).count()
      if items > 0:
         return Response({"message":"This category can not be deleted. Being refered to menu that exists in Order."})
      # category.delete()
      # return Response({"message": "Data has been deleted."})
      return super().destroy(request, *args, **kwargs)

from .pagination import MenuPagination
from .filters import MenuFilterSet

class MenuModelViewset(ModelViewSet):
   queryset = Menu.objects.select_related('category').all()
   serializer_class = MenuSerializer
   pagination_class = MenuPagination
   filter_backends = [SearchFilter, DjangoFilterBackend]
   search_fields = ['name']
   # filterset_fields = ['category__name']
   filterset_class = MenuFilterSet
   permission_classes = [IsAuthenticatedOrReadOnly]


class OrderModelViewset(ModelViewSet):
   queryset = Order.objects.prefetch_related('items').all()
   serializer_class = OrderSerializer
   permission_classes = [IsAuthenticated]
   













# Viewset:
# from rest_framework.viewsets import ViewSet
# class CategoryViewset(ViewSet):
#    def list(self, request):
#       queryset = Category.objects.all()
#       serializer = CategorySerializer(queryset, many=True) # serialization: convert queryset, model instance into json
#       return Response(serializer.data)

#    def create(self, request):
#       serializer = CategorySerializer(data = request.data)    # deserialization: convert json format into queryset / model instance
#       serializer.is_valid(raise_exception=True)
#       serializer.save()
#       return Response(serializer.data)
   
#    def retrieve(self, request, pk):
#       category = Category.objects.get(pk = pk)
#       serializer = CategorySerializer(category)
#       return Response(serializer.data)
   
#    def update(self, request, pk):
#       category = Category.objects.get(pk = pk)
#       serializer = CategorySerializer(category, data = request.data)
#       serializer.is_valid(raise_exception=True)
#       serializer.save()
#       return Response(serializer.data)
   
#    def partial_update(self, request, pk):
#       category = Category.objects.get(pk = pk)
#       serializer = CategorySerializer(category, data = request.data, partial = True)
#       serializer.is_valid(raise_exception=True)
#       serializer.save()
#       return Response(serializer.data)
   
#    def destroy(self, request, pk):
#       category = Category.objects.get(pk = pk)
#       items = OrderItem.objects.filter(menu__category = category).count()
#       if items > 0:
#          return Response({"message":"This category can not be deleted. Being refered to menu that exists in Order."})
#       category.delete()
#       return Response({"message": "Data has been deleted."})

# table, invetory, review







# Mixins with genericapiView
# from rest_framework.mixins import *
# from rest_framework.generics import GenericAPIView
# class CategoryMixin(GenericAPIView, ListModelMixin, CreateModelMixin):
#    queryset = Category.objects.all()
#    serializer_class = CategorySerializer
   
#    def get(self,request):
#       return self.list(request)
   
#    def post(self,request):
#       return self.create(request)


# class CategoryDetailMixin(GenericAPIView, RetrieveModelMixin , UpdateModelMixin, DestroyModelMixin):
#    queryset = Category.objects.all()
#    serializer_class = CategorySerializer
   
#    def get(self, request, pk):
#       return self.retrieve(request,pk)
   
#    def put(self, request, pk):
#       return self.update(request, pk)
   
#    def patch(self, request, pk):
#       return self.partial_update(request, pk)
   
#    def delete(self, request, pk):
#       category = self.get_object()
#       items = OrderItem.objects.filter(menu__category = category).count()
#       if items > 0:
#          return Response({"message":"This category can not be deleted. Being refered to menu that exists in Order."})
#       category.delete()
#       return Response({"message": "Data has been deleted."})
   
   # def delete(self, request, pk):
   #    category = self.get_object()
   #    items = OrderItem.objects.filter(menu__category = category).count()
   #    if items > 0:
   #       return Response({"message":"This category can not be deleted. Being refered to menu that exists in Order."})
   #    return self.destroy(request, pk)





# GenericAPIView
# from rest_framework.generics import GenericAPIView
# class CategoryGenericView(GenericAPIView):
#    queryset = Category.objects.all()
#    serializer_class = CategorySerializer
   
#    def get(self, request):
#       queryset = self.get_queryset()
#       serializer = self.get_serializer(queryset, many=True) # serialization: convert queryset, model instance into json
#       return Response(serializer.data)
   
#    def post(self, request):
#       serializer = self.get_serializer(data = request.data)    # deserialization: convert json format into queryset / model instance
#       serializer.is_valid(raise_exception=True)
#       serializer.save()
#       return Response(serializer.data)


# class CategoryDetail(GenericAPIView):
#    queryset = Category.objects.all()
#    serializer_class = CategorySerializer
#    # lookup_field = 'id'
   
#    def get(self, request, pk):
#       category = self.get_object()
#       serializer = self.get_serializer(category)
#       return Response(serializer.data)
   
#    def put(self, request, pk):
#       category = self.get_object()
#       serializer = self.get_serializer(category, data = request.data)
#       serializer.is_valid(raise_exception=True)
#       serializer.save()
#       return Response(serializer.data)
   
#    def patch(self, request, pk):
#       category = self.get_object()
#       serializer = self.get_serializer(category, data = request.data, partial=True)
#       serializer.is_valid(raise_exception=True)
#       serializer.save()
#       return Response(serializer.data)
   
#    def delete(self, request, pk):
#       category = self.get_object()
#       items = OrderItem.objects.filter(menu__category = category).count()
#       if items > 0:
#          return Response({"message":"This category can not be deleted. Being refered to menu that exists in Order."})
#       category.delete()
#       return Response({"message": "Data has been deleted."})

# APIView
# from rest_framework.views import APIView

# class CategoryView(APIView):
#    def get(self, request):
#       queryset = Category.objects.all()
#       serializer = CategorySerializer(queryset, many=True) # serialization: convert queryset, model instance into json
#       return Response(serializer.data)
   
#    def post(self, request):
#       serializer = CategorySerializer(data = request.data)    # deserialization: convert json format into queryset / model instance
#       serializer.is_valid(raise_exception=True)
#       serializer.save()
#       return Response(serializer.data)

# class CategoryDetailView(APIView):
#    def get(self, request, id):
#       category = Category.objects.get(id = id)
#       serializer = CategorySerializer(category)
#       return Response(serializer.data)
   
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
