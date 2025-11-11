from rest_framework import serializers
from .models import (
    Vehiculo, Aeronave, Conductor, Piloto, Cliente, Carga, Ruta, Despacho
)

class VehiculoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehiculo
        fields = "__all__"


class AeronaveSerializer(serializers.ModelSerializer):
    class Meta:
        model = Aeronave
        fields = "__all__"


class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = "__all__"


class CargaSerializer(serializers.ModelSerializer):
    cliente_nombre = serializers.ReadOnlyField(source="cliente.nombre")

    class Meta:
        model = Carga
        fields = ["id", "descripcion", "peso_kg", "fragil", "cliente", "cliente_nombre"]


class RutaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ruta
        fields = "__all__"


class ConductorSerializer(serializers.ModelSerializer):
    vehiculo_patente = serializers.ReadOnlyField(source="vehiculo.patente")

    class Meta:
        model = Conductor
        fields = ["id", "nombre", "licencia", "telefono", "vehiculo", "vehiculo_patente"]


class PilotoSerializer(serializers.ModelSerializer):
    aeronave_matricula = serializers.ReadOnlyField(source="aeronave.matricula")

    class Meta:
        model = Piloto
        fields = ["id", "nombre", "licencia_vuelo", "telefono", "aeronave", "aeronave_matricula"]


class DespachoSerializer(serializers.ModelSerializer):
    ruta_desc = serializers.ReadOnlyField(source="ruta.__str__")
    carga_desc = serializers.ReadOnlyField(source="carga.descripcion")
    vehiculo_patente = serializers.ReadOnlyField(source="vehiculo.patente")
    aeronave_matricula = serializers.ReadOnlyField(source="aeronave.matricula")

    class Meta:
        model = Despacho
        fields = [
            "id", "fecha_creacion", "estado", "ruta", "ruta_desc", "carga", "carga_desc",
            "vehiculo", "vehiculo_patente", "aeronave", "aeronave_matricula",
            "conductor", "piloto", "observaciones",
        ]

    def validate(self, attrs):
        vehiculo = attrs.get("vehiculo")
        aeronave = attrs.get("aeronave")
        conductor = attrs.get("conductor")
        piloto = attrs.get("piloto")

        if not vehiculo and not aeronave:
            raise serializers.ValidationError("Debe seleccionar Vehículo o Aeronave.")
        if vehiculo and piloto:
            raise serializers.ValidationError("Si usa Vehículo, no asigne Piloto.")
        if aeronave and conductor:
            raise serializers.ValidationError("Si usa Aeronave, no asigne Conductor.")
        return attrs
