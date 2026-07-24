from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import CustomUser
from rest_framework_simplejwt.tokens import RefreshToken

class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = "__all__"

    def create(self, validated_data):

        user = CustomUser.objects.create_user(
            account_number=validated_data.get("account_number"),
            password=validated_data.get("password")
        )

        user.first_name = validated_data.get("first_name")
        user.last_name = validated_data.get("last_name")
        user.balance = validated_data.get("balance")
        user.phone = validated_data.get("phone")
        user.save()

        return user


class LoginSerializer(serializers.Serializer):

    account_number = serializers.CharField()
    password = serializers.CharField()

    def validate(self, attrs):

        user = authenticate(
            username=attrs["account_number"],
            password=attrs["password"]
        )

        if not user:
            raise serializers.ValidationError("Hisob raqami yoki parol xato.")

        refresh = RefreshToken.for_user(user)

        return {
            "refresh":str(refresh),
            "access":str(refresh.access_token)
        }

class RefreshSerializer(serializers.Serializer):
    refresh = serializers.CharField()
    password = serializers.CharField(write_only = True)

    def validate(self, attrs):
        refresh_token = attrs.get("refresh")

        try:
            token = RefreshToken(RefreshToken)
            return {
                "access": str(token.access_token)
            }

        except TokenError:
            raise serializers.ValidationError("xatolik bor")

