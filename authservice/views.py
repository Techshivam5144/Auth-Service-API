
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken  # pyright: ignore[reportMissingImports]

from .serializers import RegisterSerializer, LoginSerializer, ProfileSerializer, ChangePasswordSerializer
from .models import User, PasswordResetToken
import secrets


class RegisterView(APIView):
    def post(self, req):
        serializer = RegisterSerializer(data=req.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LoginView(APIView):
    def post(self, req):
        serializer = LoginSerializer(data=req.data)
        if serializer.is_valid():
            userobj = serializer.validated_data['user']
            refreshtoken = RefreshToken.for_user(userobj)
            return Response({
                "refresh": str(refreshtoken),
                "access": str(refreshtoken.access_token)
            }, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, req):
        existingtokenobj = RefreshToken(req.data["refresh"])
        existingtokenobj.blacklist()
        return Response({"message": "Loggedout successfully buddy"}, status=status.HTTP_200_OK)


class ProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, req):
        serializer = ProfileSerializer(req.user)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, req):
        serializer = ProfileSerializer(instance=req.user, data=req.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ChangePasswordView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, req):
        serializer = ChangePasswordSerializer(instance=req.user, data=req.data)
        if serializer.is_valid():
            userobj = req.user
            userobj.set_password(serializer.validated_data['newpassword'])
            userobj.save()
            return Response({"message": "password successfully changed"}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PasswordResetRequestView(APIView):
    def post(self, req):
        email = req.data.get('email')
        userobj = User.objects.filter(email=email).first()
        if userobj:
            token = secrets.token_urlsafe(32)
            PRTobj = PasswordResetToken(user=userobj, token=token)
            PRTobj.save()
            return Response({"token": token}, status=status.HTTP_200_OK)
        return Response({"error": "usermail dont exist"}, status=status.HTTP_400_BAD_REQUEST)


class PasswordResetConfirmView(APIView):
    def post(self, req):
        token = req.data.get('token')
        newpassword = req.data.get('newpassword')
        confirmpassword = req.data.get('confirmpassword')
        if newpassword != confirmpassword:
            return Response({"error": "both passwords should match"}, status=status.HTTP_400_BAD_REQUEST)
        PRTobj = PasswordResetToken.objects.filter(token=token).first()
        if PRTobj and PRTobj.isused == False:
            userobj = PRTobj.user
            userobj.set_password(newpassword)
            userobj.save()
            PRTobj.isused = True
            PRTobj.save()
            return Response({"success": "password reset successfull"}, status=status.HTTP_200_OK)
        return Response({"error": "token dont exist or token is already used"}, status=status.HTTP_400_BAD_REQUEST)