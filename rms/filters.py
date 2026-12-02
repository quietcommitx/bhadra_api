from django_filters.rest_framework import FilterSet
from .models import Menu
class MenuFilterSet(FilterSet):
   class Meta:
      model = Menu
      # fields = ['category__name']
      fields = {
         'category__name': ['exact', 'contains'],
         'price': ['gte', 'lte'],
      }