
from rest_framework import status
from .models import User

from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .serializers import UserSerializer
from django.contrib.auth import authenticate
# Create your views here.

@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
    username = request.data.get('username')
    password = request.data.get('password')
    user = authenticate(request, username=username, password=password)
    if  user:
        token, _ = Token.objects.get_or_create(user=user)
        return Response({'token': token.key}, status=status.HTTP_200_OK)
    else:
        return Response({'error': 'Invalid credentials'} ,status=status.HTTP_401_UNAUTHORIZED) 


@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

    








# def login(request):
#     if request.method == "POST":
#         email = request.POST.get('email')
#         password = request.POST.get('password')
#         try:
#             user = User.objects.get(email=email)

#             if check_password(password,user.password):
#                 request.session['user_id'] = user.id
#                 request.session['username'] = user.name
#                 return redirect('home')
#             else:
#                 return render(request, 'login.html', {'msg': 'Wrong password', 'status': 'fail'})
#         except User.DoesNotExist:
#             return render(request, 'login.html', {'msg': 'User not found', 'status': 'fail'})
#     else:
#         return render(request,"login.html")

# def logout(request):
#     request.session.flush()
#     return redirect('login')
