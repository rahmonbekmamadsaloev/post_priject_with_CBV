from rest_framework import serializers
from .models import Post

class POSTSerializers (serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = '__all__'
        read_only_fields = ('id', "create_add")


    