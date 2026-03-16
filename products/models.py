from django.db import models

class Products(models.Model):
    CATEGORY_CHOICES = [
        ("electronics", "Electronics"),
        ("clothing", "Clothing"),
        ("books", "Books"),
        ("home", "Home"),
    ]

    name = models.CharField(max_length=120)
    description = models.TextField()
    image = models.ImageField(upload_to='products/')
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock_quantity = models.IntegerField()
    sku = models.CharField(max_length=50, unique=True)
    created_at = models.DateField(auto_now_add=True)
    is_available = models.BooleanField(default=True)



    def __str__(self):
        return str(self.name)