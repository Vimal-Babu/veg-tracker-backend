from django.db import models

# Create your models here.

from django.db import models

class Expense(models.Model):
    item = models.TextField(max_length=100)
    amount = models.DecimalField(max_digits=10,decimal_places=2)
    data = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.item} - ₹{self.amount}"
    
    