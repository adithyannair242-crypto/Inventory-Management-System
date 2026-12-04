from django.db import models


class Category(models.Model):
    category_id = models.AutoField(primary_key=True)
    category_name = models.CharField(max_length=100)

    class Meta:
        db_table = 'categories'
        managed = False

    def __str__(self):
        return self.category_name


class Product(models.Model):
    product_id = models.AutoField(primary_key=True)
    product_name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    quantity = models.IntegerField(null=True)

    category = models.ForeignKey(
        Category,
        on_delete=models.DO_NOTHING,
        db_column='category_id',
        null=True
    )

    class Meta:
        db_table = 'products'
        managed = False

    def __str__(self):
        return self.product_name

# Create your models here.
