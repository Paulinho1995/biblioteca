from rest_framework import serializers
from .models import Leitor


class LeitorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Leitor
        fields = ['id', 'nome', 'email', 'senha', 'data_cadastro']
        read_only_fields = ['id', 'data_cadastro']
        extra_kwargs = {
            'senha': {'write_only': True},
        }