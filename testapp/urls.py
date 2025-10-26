from django.urls import path
from . import views

urlpatterns = [
    path('calculate/', views.CalculationAPIView.as_view(), name='calculate'),
]