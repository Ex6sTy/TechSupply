from django.db import models
from django.core.validators import MinValueValidator
from django.utils import timezone

class NetworkNode(models.Model):
    """
    Узел сети электроники:
    - завод (уровень 0: supplier=None)
    - розничная сеть / ИП (уровни 1+)
    Иерархия задаётся ссылкой на поставщика (supplier).
    """
    name = models.CharField('Название', max_length=255)

    email = models.EmailField('Email', blank=True)
    country = models.CharField('Страна', max_length=100)
    city = models.CharField('Город', max_length=100)
    street = models.CharField('Улица', max_length=120, blank=True)
    building = models.CharField('Номер дома', max_length=30, blank=True)

    supplier = models.ForeignKey(
        'self',
        verbose_name='Поставщик',
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name='clients',
    )

    debt_to_supplier = models.DecimalField(
        'Задолженность перед поставщиком',
        max_digits=12,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(0)],
        help_text='В денежном выражении, с точностью до копеек'
    )

    created_at = models.DateTimeField('Создано', default=timezone.now, editable=False)

    class Meta:
        verbose_name = 'Узел сети'
        verbose_name_plural = 'Узлы сети'
        ordering = ['country', 'city', 'name']

    def __str__(self):
        return self.name

    @property
    def level(self) -> int:
        lvl, cur = 0, self.supplier
        while cur is not None:
            lvl += 1
            cur = cur.supplier
        return lvl

class Product(models.Model):
    """
    Продукт, доступный у конкретного узла сети.
    """
    node = models.ForeignKey(
        NetworkNode,
        verbose_name='Узел',
        on_delete=models.CASCADE,
        related_name='products'
    )
    title = models.CharField('Название', max_length=255)
    model = models.CharField('Модель', max_length=255)
    market_release_date = models.DateField('Дата выхода на рынок')

    class Meta:
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'
        unique_together = ('node', 'title', 'model')

    def __str__(self):
        return f'{self.title} {self.model}'

