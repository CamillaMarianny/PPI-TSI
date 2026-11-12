from django.db import models
import uuid

class FundoImobiliario(models.Model):
    """"
    Representa a entidade de um Fundo de Investimento Imobiliário (FII) na base de dados.
    Herda de models.Model para usufruir de todos os recursos do ORM do Django.
    """
    #O comentário acima é uma docstring: Padrão para documentação de código.
    
    #Lista de tuplas (chave_banco, rotulo_exebicao) para restringir o setor
    SETOR_CHOICES = [
        ('hospital', 'Hospital'), ('hotel', 'Hotel'), ('hibrido',
'Híbrido'),
        ('lajes_corporativas', 'Lajes Corporativas'),
        ('logistica', 'Logística'), ('outros', 'Outros'),
        ('residencial', 'Residencial'),
        ('titulos_valores_mobiliarios', 'Títulos e Val. Mob.')
]
    
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
        )

    codigo = models.CharField(
        max_length=8,
        null=False,
        blank=False
        )

    setor = models.CharField(
        max_length=30,
        null=False,
        blank=False,
        choices=SETOR_CHOICES
        )
    
    dividend_yield_medio_12m = models.DecimalField(
        null=False,
        blank=False,
        max_digits=5,
        decimal_places=2
        )
    
    vacancia_financeira = models.DecimalField(
        null=False,
        blank=False,
        max_digits=5,
        decimal_places=2
        
        )
    
    vacancia_fisica = models.DecimalField(
        null=False,
        blank=False,
        max_digits=5,
        decimal_places=2)
    
    quantidade_ativos = models.IntegerField(
        null=False,
        blank=False,
        default=0
        )
    
    #def __str__(self):
        #return f""