
from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import User


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(max_length=100, write_only=True)
    confirmpassword = serializers.CharField(max_length=100, write_only=True)

    def validate(self, reqdatadict):
        if reqdatadict['password'] == reqdatadict['confirmpassword']:
            return reqdatadict
        raise serializers.ValidationError("passwords do not match")

    def create(self, reqdatadict):
        userobj = User.objects.create_user(email=reqdatadict['email'], password=reqdatadict['password'])
        userobj.fullname = reqdatadict["fullname"]
        userobj.save()
        return userobj

    class Meta:
        model = User
        fields = ["email", "fullname", "password", "confirmpassword"]


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(max_length=100, write_only=True)

    def validate(self, reqdatadict):
        usermail = reqdatadict['email']
        passwordgiven = reqdatadict["password"]
        userobj = authenticate(email=usermail, password=passwordgiven)
        if userobj:
            reqdatadict['user'] = userobj
            return reqdatadict
        raise serializers.ValidationError('username or password is incorrect')


class ProfileSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(read_only=True)

    def update(self, userobj, reqdatadict):
        userobj.fullname = reqdatadict["fullname"]
        userobj.save()
        return userobj

    class Meta:
        model = User
        fields = ["email", "fullname", "createdat"]


class ChangePasswordSerializer(serializers.Serializer):
    oldpassword = serializers.CharField(max_length=100)
    newpassword = serializers.CharField(max_length=100)
    confirmpassword = serializers.CharField(max_length=100)

    def validate(self, reqdatadict):
        userobj = self.instance
        if userobj.check_password(reqdatadict['oldpassword']) and reqdatadict['newpassword'] == reqdatadict['confirmpassword']:
            return reqdatadict
        raise serializers.ValidationError("old password is wrong or passwords do not match")