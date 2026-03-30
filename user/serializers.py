from rest_framework import serializers
from .models import User
from django.contrib.auth.hashers import make_password
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'
        extra_kwargs = {
            'password': {'write_only': True}  
        }
    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


  











    # def create(self, validated_data):
    #     validated_data['password'] = make_password(validated_data['password'])
    #     return User.objects.create(**validated_data)
       