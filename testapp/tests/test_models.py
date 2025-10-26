from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation


class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculation_model_creation(self):
        """Test creating a Calculation model instance."""
        calculation = Calculation.objects.create(
            first_number=10.5,
            second_number=5.2,
            operation='add',
            result=15.7
        )
        self.assertEqual(calculation.first_number, 10.5)
        self.assertEqual(calculation.second_number, 5.2)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 15.7)
        self.assertIsNotNone(calculation.timestamp)

    def test_calculation_model_string_representation(self):
        """Test the __str__ method of the Calculation model."""
        calculation = Calculation.objects.create(
            first_number=10.5,
            second_number=5.2,
            operation='add',
            result=15.7
        )
        self.assertEqual(str(calculation), "10.5 add 5.2 = 15.7")