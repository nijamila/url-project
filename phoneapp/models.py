from django.db import models

class Categories(models.Model):
    category_name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True, verbose_name='Text')
    picture = models.ImageField(upload_to='photos/%Y/%m/%d', blank=True, null=True)

    def __str__(self):
        return self.title

class Suppliers(models.Model):
    company_name = models.CharField(max_length=100)
    contact_name = models.CharField(max_length=100)
    contact_title = models.CharField(max_length=100)
    address = models.TextField(blank=True, null=True, verbose_name='Text')
    city = models.TextField(blank=True, null=True, verbose_name='Text')
    country = models.TextField(blank=True, null=True, verbose_name='Text')
    phone = models.CharField(max_length=100)

    def __str__(self):
        return self.company_name


class Products(models.Model):
    product_name = models.CharField(max_length=100)
    category = models.ForeignKey(Categories, on_delete=models.CASCADE)
    supplier = models.ForeignKey(Suppliers, on_delete=models.CASCADE)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity_per_unit = models.CharField(max_length=100)
    units_in_order = models.IntegerField(default=0)
    units_in_stock = models.IntegerField(default=0)
    reorder_level = models.IntegerField(default=0)
    discontinued = models.BooleanField(default=False)

    def __str__(self):
        return self.product_name