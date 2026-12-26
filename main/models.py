from django.db import models
from django.core.exceptions import ValidationError

class FinancialType(models.TextChoices):
    INCOME = 'income', 'Entrada'
    EXPENSE = 'expense', 'Saída'
    

class Category(models.Model):
    type = models.CharField(max_length=10, choices=FinancialType.choices)
    name = models.CharField(max_length=20)

    def __str__(self):
        return self.name


class Subcategory(models.Model):
    name = models.CharField(max_length=20)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='subcategories')

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['name', 'category'], name='unique_subcategory_per_category')
        ]

    def __str__(self):
        return self.name


class Transaction(models.Model):

    PAYMENT_METHODS = [
        ('credit', 'Cartão de Crédito'),
        ('pix', 'Pix')
    ]

    type = models.CharField(max_length=10, choices=FinancialType.choices)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHODS, blank=True)
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    subcategory = models.ForeignKey(Subcategory, on_delete=models.PROTECT, blank=True, null=True)
    date = models.DateField()
    description = models.CharField(max_length=100)
    value = models.DecimalField(max_digits=12, decimal_places=2)
    commentary = models.TextField(blank=True)

    def __str__(self):
        return self.description

    def clean(self):
        super().clean()

        errors = {}

        if self.type == 'income' and self.payment_method:
            errors['payment_method'] = ('Entradas não podem possuir forma de pagamento.')

        if self.type == 'expense' and not self.payment_method:
            errors['payment_method'] = ('Saídas precisam possuir uma forma de pagamento.')

        if self.category_id is not None:
            if self.category.type != self.type:
                errors['category'] = ('A categoria selecionada não corresponde ao tipo de transação.')

        if self.subcategory_id is not None:
            if self.subcategory.category_id != self.category_id:
                errors['subcategory'] = ('A subcategoria não pertence a categoria selecionada.')

        if errors:
            raise ValidationError(errors)

    # transaction.full_clean()
    # transaction.save()
    # Se eu não adicionar o full_clean() antes do save(), o método clean terá sido em vão pq salvou sem executar a validação