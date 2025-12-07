from django.db import models
from django.conf import settings
from django.core import validators
from django.core.validators import (
    MinLengthValidator,
    MinValueValidator,
    RegexValidator,
    URLValidator
)

class Rubric(models.Model):
    name = models.CharField(max_length=20, db_index=True,
                            verbose_name='Название',
                            validators=[
            MinLengthValidator(3, message='Название рубрики должно содержать минимум 3 символа')
        ])
    def __str__(self):
        return self.name
    class Meta:
        verbose_name_plural = 'Рубрики'
        verbose_name = 'Рубрика'
        ordering = ['name'] 


class Bb(models.Model):
    title = models.CharField(max_length=50, verbose_name='Товар',
                             validators=[
            MinLengthValidator(4, message='Название должно быть не короче 4 символов'),
            RegexValidator(
                regex=r'^.{4,}$',
                message='Название товара слишком короткое'
            )
        ]
    )

    content = models.TextField(
        verbose_name='Описание',
        validators=[
            MinLengthValidator(5, message='Описание должно содержать минимум 5 символов')
        ]
    )

    price = models.FloatField(
        verbose_name='Цена',
        validators=[
            MinValueValidator(1, message='Цена должна быть больше или равна 0')
        ]
    )

    email = models.EmailField(
    verbose_name='Контактный email',
    blank=True, null=True)


    website = models.URLField(
        verbose_name='Сайт',
        blank=True,
        validators=[
            URLValidator(message='Введите корректный URL')
        ]
    )

    published = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
        verbose_name='Опубликовано'
    )

    rubric = models.ForeignKey(
        Rubric,
        null=True,
        on_delete=models.PROTECT,
        verbose_name='Рубрика'
    )
    
    class Meta:
        verbose_name_plural = 'Объявления'
        verbose_name = 'Объявление'
        ordering = ['-published'] 


class AdUser(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        verbose_name='Пользователь'
    )
    is_activated = models.BooleanField(
        default=True,
        verbose_name='Активирован'
    )

    def __str__(self):
        return str(self.user)
    
class Spare(models.Model):
    name = models.CharField(max_length=30,
                            verbose_name='Деталь',
                            validators=[
            MinLengthValidator(2, message='Название детали слишком короткое')
        ]
    )

    def __str__(self):
        return self.name


class Machine(models.Model):
    name = models.CharField(max_length=30,
                            verbose_name='Машина',
                            validators=[
            MinLengthValidator(3, message='Название машины должно содержать минимум 3 символа')
        ]
    )
    spares = models.ManyToManyField(Spare,
                                    verbose_name='Комплектующие'
    )

    def __str__(self):
        return self.name