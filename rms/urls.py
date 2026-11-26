from django.urls import path
from .views import *

urlpatterns = [
   # mixins
   path('category/', CategoryMixin.as_view()),
   path('category/<pk>/', CategoryDetail.as_view()),
   
   
   # generic
   # path('category/', CategoryGenericView.as_view()),
   # path('category/<pk>/', CategoryDetail.as_view()),
   
   # class based
   # path('category/', CategoryView.as_view()),
   # path('category/<id>/', CategoryDetailView.as_view()),
   
   # function based
   # path('category/', category),
   # path('category/<id>/', category_detail),
]

