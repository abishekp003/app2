from rest_framework import serializers
from django.contrib.auth.models import User
from .models import application, job


class RegisterSerializer(serializers.ModelSerializer):
    email=serializers.EmailField(required=True)
    
    class Meta:
        model = User
        fields = ['username','email','password']
        
class JobSerializer(serializers.ModelSerializer):
    created_by=serializers.StringRelatedField()
    
    class Meta:
        model =job
        fields="__all__"
        
class ApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model=application        
        fields="__all__"
                    
    
        
       
              