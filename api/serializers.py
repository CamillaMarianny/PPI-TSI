from rest_framework import serializers
from api.models import FundoImobiliario


class FundoImobiliarioSerializer(serializers.ModelSerializer):
    """
    Serialazer responsavel por converter instâncias do modelo FundoImobiliario em representações nativas do Python (para envio em JSON/XML) e vice-versa, além de validar os dados recebidos nas requesições da API.   
    """

    class Meta:
        # Define qual modelo do Django ORM este serializer utilizará como base
        model = FundoImobiliario

        # Lista explícita dos campos que serão expostos/serelizados pela API
        fields = [
            'id',
            'codigo',
            'setor',
            'dividend_yield_medio_12m',
            'vacancia_financeira',
            'vacancia_fisica',
            'quantidade_ativos'
        ]