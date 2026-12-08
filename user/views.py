from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth import get_user_model, authenticate
User = get_user_model()
from rest_framework.authtoken.models import Token
# from django.contrib.auth.models import User
# Create your views here.

class LoginAPIView(APIView):
   def post(self, request):
      get_username = request.data.get('username')
      get_password = request.data.get('password')
      if get_username is None or get_password is None:
         return Response({"message": "Both credentials required."})
      user = authenticate(username = get_username, password = get_password)      # User.objects.filter(username=username, password = password)
      if user:
         token,_ = Token.objects.get_or_create(user = user)
         return Response({"token":token.key})
      
      return Response({"message":"Invalid Credentials"})

# request.data = {"username":"abc","password":"123"}
