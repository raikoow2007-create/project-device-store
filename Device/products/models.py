from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)
    quantity = models.PositiveIntegerField()
    image = models.TextField()
    category = models.ForeignKey(
        'Categories',  
        on_delete=models.CASCADE,
        null=True,
        blank=True,
    )
    class Meta:
        verbose_name = 'Product'
        verbose_name_plural = 'Products'
  
    def __str__(self):
        return f'Продукт: {self.name} | Категория: {self.category.name}'


class Categories(models.Model):
    name = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank=True,null=True)

    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.name
    