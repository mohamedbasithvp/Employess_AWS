from rest_framework import serializers
from . models import Employess

class EmpSerializer(serializers.ModelSerializer):
    class Meta:
        model=Employess
        fields='__all__'