from rest_framework import serializers
from .models import Category, Menu


class CategorySerializer(serializers.ModelSerializer):
   class Meta:
      model = Category
      # fields = '__all__'    # fields to be serialized and included in api
      fields = ['id','name']
      # exclude = ['id']        # fields to be excluded from api, fields are not serialized
   
   
   def save(self, **kwargs):         # override existing save method: handles both create and update
      item = Category.objects.filter(name = self.validated_data.get('name'))
      if item.exists():
         raise serializers.ValidationError({"message": "This category already exists."})
      return super().save(**kwargs)
   
   # def create(self, validated_data):         # override existing create method
   #    item = Category.objects.filter(name = validated_data.get('name'))
   #    if item.exists():
   #       raise serializers.ValidationError({"message": "This category already exists."})
   #    return super().create(validated_data)

class MenuSerializer(serializers.ModelSerializer):
   price_with_vat = serializers.SerializerMethodField()
   # category = serializers.StringRelatedField()
   # category_id = serializers.PrimaryKeyRelatedField(queryset = Category.objects.all())
   category = CategorySerializer()
   class Meta:
      model = Menu
      fields = ['name','description','price','price_with_vat','category',]
   
   def get_price_with_vat(self, obj:Menu):
      return obj.price * 0.13 + obj.price

   # price with 10% discount









# class CategorySerializer(serializers.Serializer):
#    id = serializers.IntegerField(read_only=True)
#    name = serializers.CharField()
   
#    def create(self, validated_data):
#       category = Category.objects.create(**validated_data)
#       # Category.objects.create(name=validated_data.get('name'), age = validated_data.get('age'), contact = validated_data.get('contact'))
#       return category
#       # {"name":"new",'age':50, "contact": "Kathmandu"}

#    def update(self, instance, validated_data):
#       instance.name = validated_data.get('name', instance.name)
#       instance.save()
#       return instance