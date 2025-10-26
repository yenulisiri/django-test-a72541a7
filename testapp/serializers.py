from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation

class CalculationSerializer(serializers.ModelSerializer):
    """
    Serializer for the Calculation model.
    Validates the input data and handles data conversion.
    """
    class Meta:
        model = Calculation
        fields = '__all__'
        read_only_fields = ['result', 'timestamp']  # Result is calculated in the view

    def validate(self, data):
        """
        Custom validation to prevent division by zero.
        """
        if data['operation'] == 'divide' and data['second_number'] == 0:
            raise serializers.ValidationError("Cannot divide by zero.")
        return data