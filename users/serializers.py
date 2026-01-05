from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()

class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'password', 'business_name', 'currency', 'logo', 'bank_name', 'account_number', 'account_name')
    
    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password'],
            business_name=validated_data.get('business_name', ''),
            currency=validated_data.get('currency', 'NGN'),
            logo=validated_data.get('logo', None),
            bank_name=validated_data.get('bank_name', ''),
            account_number=validated_data.get('account_number', ''),
            account_name=validated_data.get('account_name', '')
        )
        return user

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'business_name', 'currency', 'logo', 'bank_name', 'account_number', 'account_name')
