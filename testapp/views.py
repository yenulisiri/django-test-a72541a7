from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import CalculationSerializer
from rest_framework.permissions import AllowAny


class CalculationAPIView(APIView):
    """
    API view for performing calculations.
    Supports POST requests to perform calculations and
    GET requests to retrieve calculations history.
    """
    permission_classes = [AllowAny]  #No authentication needed

    def post(self, request):
        """
        Performs the calculation based on the data provided in the request.
        """
        serializer = CalculationSerializer(data=request.data)
        if serializer.is_valid():
            first_number = serializer.validated_data['first_number']
            second_number = serializer.validated_data['second_number']
            operation = serializer.validated_data['operation']

            try:
                if operation == 'add':
                    result = first_number + second_number
                elif operation == 'subtract':
                    result = first_number - second_number
                elif operation == 'multiply':
                    result = first_number * second_number
                elif operation == 'divide':
                    if second_number == 0:
                        return Response({"error": "Cannot divide by zero."}, status=status.HTTP_400_BAD_REQUEST)
                    result = first_number / second_number
                else:
                    return Response({"error": "Invalid operation."}, status=status.HTTP_400_BAD_REQUEST)

                serializer.validated_data['result'] = result
                serializer.save(result=result)  # Save the result to the database
                return Response(serializer.data, status=status.HTTP_201_CREATED)

            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request):
        """
        Retrieves the history of calculations.
        """
        calculations = Calculation.objects.all()
        serializer = CalculationSerializer(calculations, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)