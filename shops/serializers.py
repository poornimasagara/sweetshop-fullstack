from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Sweet, Purchase, RestockLog

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ("id", "username", "email", "password")

    def create(self, validated_data):
        return User.objects.create_user(
            username=validated_data.get("username") or validated_data["email"],
            email=validated_data["email"],
            password=validated_data["password"],
        )

class SweetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sweet
        fields = "__all__"
        read_only_fields = ("id", "created_by", "created_at", "updated_at")

class RestockSerializer(serializers.Serializer):
    quantity = serializers.IntegerField(min_value=1)
    note = serializers.CharField(required=False, allow_blank=True)
