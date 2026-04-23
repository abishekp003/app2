from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import application, job

from .serializers import ApplicationSerializer  
from .serializers import JobSerializer
from .serializers import RegisterSerializer

@api_view(['GET'])
def hello_api(request):
    return Response({'message': 'Hello, World!'})

@api_view(['POST'])
def register_user(request):
    serializer=RegisterSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save() #save user
        return Response({'message':'User registered successfully'}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def basic_login(request):
    username = request.data.get('username')
    password = request.data.get('password')

    if not username or not password:
        return Response(
            {"message": "Username and password required"},
            status=status.HTTP_400_BAD_REQUEST
        )

    user = authenticate(username=username, password=password)

    if user is not None:
        return Response(
            {"user_id":user.id,"username":user.username,"message": "login successfully"},
            status=status.HTTP_200_OK
        )
    else:
        return Response(
            {"message": "invalid credentials"},
            status=status.HTTP_401_UNAUTHORIZED
        )
        
@api_view(['GET'])
def job_list(request):
    jobs=job.objects.all()
    serializer =JobSerializer(jobs,many=True)
    return Response(serializer.data)
    
@api_view(['POST'])
def apply_job(request):
    serializer=ApplicationSerializer(data=request.data)
    job_id=request.data.get("job")
    applicant_id=request.data.get("applicant")
    if application.objects.filter(job_id=job_id,applicant_id=applicant_id).exists():
        return Response({"message":'you have already applied!'},status=status.HTTP_400_BAD_REQUEST)
    if serializer.is_valid():
        serializer.save()
        return Response({"message":"application submitted"},status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)           