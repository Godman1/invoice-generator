from rest_framework import serializers
from .models import Client
from rest_framework.validators import UniqueTogetherValidator

class ClientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = ('id', 'name', 'email', 'phone', 'address', 'created_at')
        read_only_fields = ('id', 'created_at')
        
        # The UniqueTogetherValidator is implicitly handled by generic views using the model constraints,
        # but adding it here ensures better error messaging in DRF if needed.
        # However, since 'user' is part of the unique constraint but not in the fields (it's set automatically),
        # we rely on the view perform_create or model validation.
