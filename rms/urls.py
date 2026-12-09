from django.urls import path
from .views import *
from rest_framework import routers

router = routers.SimpleRouter()
router.register(r'category', CategoryModelViewset, basename = 'category')
router.register(r'menu', MenuModelViewset, basename = 'menu')
router.register(r'order', OrderModelViewset, basename = 'order')

urlpatterns = [
   # mixins
   # path('category/', CategoryViewset.as_view({'get':'list', 'post':'create'})),
   # path('category/<pk>/', CategoryViewset.as_view({'get':'retrieve', 'put':'update','patch':'partial_update','delete':'destroy'})),
   
   
   # generic
   # path('category/', CategoryGenericView.as_view()),
   # path('category/<pk>/', CategoryDetail.as_view()),
   
   # class based
   # path('category/', CategoryView.as_view()),
   # path('category/<id>/', CategoryDetailView.as_view()),
   
   # function based
   # path('category/', category),
   # path('category/<id>/', category_detail),
] + router.urls

