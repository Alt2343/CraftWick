from django.db import models
from django.urls import reverse
from django.core.validators import MinValueValidator,  MaxValueValidator

# Create your models here.
class Category(models.Model):
    """Категории товаров"""
    name = models.CharField('Название', max_length=100)
    slug = models.SlugField('URL', max_length=120, unique=True)
    is_active = models.BooleanField('Активна', default=True)
    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.name

class Product(models.Model):
    """Товары"""
    name = models.CharField('Название', max_length=200)
    slug = models.SlugField('URL', unique=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='product', verbose_name='Категория')
    quantity = models.PositiveIntegerField(verbose_name='Количество', default=1, help_text='0 - товара нетв наличии')
    description = models.TextField('Описание', blank=True)
    wax_type = models.CharField('Тип воска', max_length=20)
    wick_type = models.CharField('Тип фителя', max_length=20)
    scent_type = models.CharField('Тип аромата', max_length=20)
    weight = models.PositiveIntegerField(verbose_name='Вес(грамм)', validators=[MinValueValidator(20, 'Минимальный вес 20г'), MaxValueValidator(1000, 'Максимальный вес 1000г')])
    burn_time = models.PositiveIntegerField(verbose_name='Время горения(часов)', validators=[MinValueValidator(1, 'Минимум 1 час'), MaxValueValidator(200, 'Максимум 200 часов')], help_text='Общее время горения свечи')
    price = models.DecimalField('Цена', max_digits=10, decimal_places=2)
    image = models.ImageField('Фото', upload_to='products/', blank=True)
    is_active = models.BooleanField('Активно', default=True)
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'
        ordering = ['-created_at']
    def __str__(self):
        return self.name
