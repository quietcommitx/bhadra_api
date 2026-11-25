from django.urls import path
from .views import CategoryView, CategoryDetailView

urlpatterns = [
   # class based
   path('category/', CategoryView.as_view()),
   path('category/<id>/', CategoryDetailView.as_view()),
   
   # function based
   # path('category/', category),
   # path('category/<id>/', category_detail),
]

