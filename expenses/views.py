from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import Expense
from .serializers import ExpenseSerializer

class ExpenseViewSet(viewsets.ModelViewSet):
    queryset = Expense.objects.all()   # ✅ must be here
    serializer_class = ExpenseSerializer
