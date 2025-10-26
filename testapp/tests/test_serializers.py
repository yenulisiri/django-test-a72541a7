from django.test import TestCase
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer


class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculation_serializer_valid_data(self):
        """Test serializer with valid data."""
        data = {
            'first_number': 10.5,
            'second_number': 5.2,
            'operation': 'add'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())

    def test_calculation_serializer_invalid_data_division_by_zero(self):
        """Test serializer with invalid data (division by zero)."""
        data = {
            'first_number': 10.0,
            'second_number': 0.0,
            'operation': 'divide'
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)
        self.assertEqual(serializer.errors['non_field_errors'][0], "Cannot divide by zero.")

    def test_calculation_serializer_invalid_operation(self):
        """Test serializer with an invalid operation choice"""
        data = {
            'first_number': 10.0,
            'second_number': 5.0,
            'operation': 'invalid'
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('operation', serializer.errors)
        self.assertEqual(serializer.errors['operation'][0], 'Select a valid choice. invalid is not one of the available choices.')