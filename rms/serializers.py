from rest_framework import serializers
from .models import Category

class CategorySerializer(serializers.Serializer):
   id = serializers.IntegerField(read_only=True)
   name = serializers.CharField()
   
   def create(self, validated_data):
      category = Category.objects.create(**validated_data)
      # Category.objects.create(name=validated_data.get('name'), age = validated_data.get('age'), contact = validated_data.get('contact'))
      return category
      # {"name":"new",'age':50, "contact": "Kathmandu"}

   def update(self, instance, validated_data):
      instance.name = validated_data.get('name', instance.name)
      instance.save()
      return instance