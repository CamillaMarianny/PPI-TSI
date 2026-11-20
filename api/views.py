from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework import viewsets, permissions
from api.serializers import FundoImobiliarioSerializer
from api.models import FundoImobiliario


class FundoImobiliarioViewSet(viewsets.ModelViewSet):
    """
    ViewSet que fornece automaticamente as ações padrão de um CRUD completo
    (Create, Read, Update, Delete) para o modelo FundoImobiliario.

    Equivale ao "sanduíche pronto do McDonald's": com pouquíssimas linhas,
    o DRF monta e disponibiliza todos os endpoints necessários.
    """

    # 1. Consulta ao Banco (Queryset):
    # Define quais registros do banco serão expostos por este ViewSet.
    # .all() traz todos os fundos imobiliários cadastrados.
    queryset = FundoImobiliario.objects.all()

    # 2. Transformador de Dados (Serializer):
    # Indica qual serializer será usado para validar e converter os dados (JSON <-> Model).
    serializer_class = FundoImobiliarioSerializer

    # 3. Controle de Acesso (Permissions):
    # Restringe o acesso aos endpoints. Neste caso, apenas usuários autenticados
    # (logados) podem visualizar, criar, editar ou excluir os dados.
    permission_classes = [permissions.IsAuthenticated]

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    
    # Permite filtrar exatamente por codigo e setor.
    filterset_fields = ['codigo', 'setor']
    
    # Habilita busca textual nos campos de texto codigo e setor.
    search_fields = ['codigo', 'setor']
    
    # Define a ordenação padrão decrescente (o sinal -) pelo campo dividend_yield_medio_12m.
    ordering = ['-dividend_yield_medio_12m']
    
    # Restringe quais campos podem ser ordenados via URL.
    ordering_fields = [
        'dividend_yield_medio_12m',
        'setor',
        'vacancia_financeira',
        'vacancia_fisica',
        'quantidade_ativos',
    ]