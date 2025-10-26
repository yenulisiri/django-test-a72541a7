import json
from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation


class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculate_url = reverse('calculate')

    def test_calculation_api_view_post_add_positive(self):
        """TC_ADD_001_POS: Perform standard floating-point addition with positive operands"""
        data = {'first_number': 10.5, 'second_number': 5.2, 'operation': 'add'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 15.7)

    def test_calculation_api_view_post_add_negative_and_zero(self):
        """TC_ADD_002_POS: Perform floating-point addition including negative and zero operands"""
        data = {'first_number': -7.3, 'second_number': 0.0, 'operation': 'add'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -7.3)

    def test_calculation_api_view_post_add_invalid_input(self):
        """TC_ADD_001_NEG: Reject non-numeric input for floating-point operands"""
        data = {'first_number': 'abc', 'second_number': 5.0, 'operation': 'add'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('first_number', response.data)

    def test_calculation_api_view_post_add_missing_operand(self):
        """TC_ADD_002_NEG: Reject requests with missing required floating-point operands"""
        data = {'first_number': 10.0, 'operation': 'add'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('second_number', response.data)

    def test_calculation_api_view_post_subtract_positive(self):
        """FR-SUB-P-001: Perform standard floating-point subtraction"""
        data = {'first_number': 15.75, 'second_number': 5.25, 'operation': 'subtract'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 10.50)

    def test_calculation_api_view_post_subtract_negative_and_zero(self):
        """FR-SUB-P-002: Perform floating-point subtraction with negative operands and zero"""
        data = {'first_number': -8.0, 'second_number': 4.5, 'operation': 'subtract'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -12.5)

    def test_calculation_api_view_post_subtract_invalid_minuend(self):
        """FR-SUB-N-001: Reject non-numeric input for minuend"""
        data = {'first_number': 'abc', 'second_number': 5.0, 'operation': 'subtract'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('first_number', response.data)

    def test_calculation_api_view_post_subtract_missing_subtrahend(self):
        """FR-SUB-N-002: Reject request with missing subtrahend"""
        data = {'first_number': 10.0, 'operation': 'subtract'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('second_number', response.data)

    def test_calculation_api_view_post_multiply_positive(self):
        """FR-MULT-001-POS: Multiply two standard positive floating-point numbers"""
        data = {'first_number': 10.5, 'second_number': 2.0, 'operation': 'multiply'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 21.0)

    def test_calculation_api_view_post_multiply_negative_positive(self):
        """FR-MULT-002-POS: Multiply a negative floating-point number by a positive floating-point number"""
        data = {'first_number': -7.0, 'second_number': 3.5, 'operation': 'multiply'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -24.5)

    def test_calculation_api_view_post_multiply_invalid_second_operand(self):
        """FR-MULT-003-NEG: Reject request with non-numeric second operand"""
        data = {'first_number': 5.0, 'second_number': 'invalid_value', 'operation': 'multiply'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('second_number', response.data)

    def test_calculation_api_view_post_multiply_missing_first_operand(self):
        """FR-MULT-004-NEG: Reject request with missing first operand"""
        data = {'second_number': 7.0, 'operation': 'multiply'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('first_number', response.data)

    def test_calculation_api_view_post_divide_positive(self):
        """DIV_POS_001: Perform positive float division"""
        data = {'first_number': 10.5, 'second_number': 2.0, 'operation': 'divide'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 5.25)

    def test_calculation_api_view_post_divide_mixed_signs_and_zero(self):
        """DIV_POS_002: Perform division with mixed sign floats and zero numerator"""
        data1 = {'first_number': -7.5, 'second_number': 2.5, 'operation': 'divide'}
        response1 = self.client.post(self.calculate_url, data1, format='json')
        self.assertEqual(response1.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response1.data['result'], -3.0)

        data2 = {'first_number': 0.0, 'second_number': 5.0, 'operation': 'divide'}
        response2 = self.client.post(self.calculate_url, data2, format='json')
        self.assertEqual(response2.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response2.data['result'], 0.0)

    def test_calculation_api_view_post_divide_by_zero(self):
        """DIV_NEG_001: Reject division by zero"""
        data = {'first_number': 5.0, 'second_number': 0.0, 'operation': 'divide'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data, {'error': 'Cannot divide by zero.'})

    def test_calculation_api_view_post_divide_invalid_operands(self):
        """DIV_NEG_002: Reject non-numeric input for division operands"""
        data = {'first_number': 'invalid_text', 'second_number': 2.5, 'operation': 'divide'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('first_number', response.data)

    def test_calculation_api_view_get_history(self):
        """Test GET requests to retrieve calculation history."""
        Calculation.objects.create(first_number=1.0, second_number=2.0, operation='add', result=3.0)
        Calculation.objects.create(first_number=4.0, second_number=2.0, operation='subtract', result=2.0)
        response = self.client.get(self.calculate_url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)  # Verify two calculations are returned