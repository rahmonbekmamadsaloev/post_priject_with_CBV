from django.shortcuts import render
from .models import Post
from rest_framework.decorators import api_view 
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from .serializers import POSTSerializers

class PostView (APIView):
    def get (self , request ):
        post = Post.objects.all()
        serializer = POSTSerializers (post , many=True)
        return Response (serializer.data , status=status.HTTP_200_OK)
    
    def post (self , request ):
        serializer = POSTSerializers (data = request.data)
        if serializer.is_valid():
            serializer.save ()
            return Response (serializer.data , status=status.HTTP_201_CREATED)
        return Response (serializer.data , status=status.HTTP_201_CREATED)
    
class PutView (APIView):
    def get  (self , request , pk )   :
        post = Post.objects.filter(id=pk).first()
        if post:
            serializer = POSTSerializers  (post)
            return  Response (serializer.data , status=status.HTTP_200_OK)
        return Response({'massage':'post not found '}, tatus=status.HTTP_400_BAD_REQUEST)
    
    def put(self , request , pk ):
        post = Post.objects.filter(id=pk).first()
        if post :
            serializer = POSTSerializers  (post, data = request.data)
            if serializer.is_valid():
                serializer.save()
                return Response (serializer.data , status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
           
class PatchView (APIView):
    def get  (self , request , pk )   :
        post = Post.objects.filter(id=pk).first()
        if post:
            serializer = POSTSerializers  (post)
            return  Response (serializer.data , status=status.HTTP_200_OK)
        return Response({'massage':'post not found '}, tatus=status.HTTP_400_BAD_REQUEST)
    
    def patch (self , request , pk ):
        post = Post.objects.filter(id=pk).first()
        if post :
            serializer = POSTSerializers  (post, data = request.data , partial = True)
            if serializer.is_valid():
                serializer.save()
                return Response (serializer.data , status=status.HTTP_201_CREATED)
        return Response({'massage':'post not found '}, tatus=status.HTTP_400_BAD_REQUEST)
    
    def delete (self, request, pk ) :
        post = Post.objects.filter(id=pk).first()
        if post : 
           post.delete()
           return Response ({'massage':' post delete seccseful '} ,status=status.HTTP_200_OK)
        return Response ({"eror":'post not found '})




           



           
           


    

    

    
    
    












    



