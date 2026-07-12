from django.db import models
from store.models import Product


class Order(models.Model):

    STATUS = (
        ('Pending', 'Chờ xác nhận'),
        ('Processing', 'Đang xử lý'),
        ('Shipping', 'Đang giao'),
        ('Completed', 'Hoàn thành'),
        ('Cancelled', 'Đã hủy'),
    )

    fullname = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    address = models.TextField()

    total = models.DecimalField(max_digits=12, decimal_places=2)

    status = models.CharField(
        max_length=20,
        choices=STATUS,
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Đơn #{self.id}"


class OrderItem(models.Model):

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name='items'
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField(default=1)

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    def subtotal(self):
        return self.quantity * self.price