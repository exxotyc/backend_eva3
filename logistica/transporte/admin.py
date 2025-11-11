from django.contrib import admin
from .models import (
    Vehiculo, Aeronave, Conductor, Piloto, Cliente, Carga, Ruta, Despacho
)

@admin.register(Vehiculo)
class VehiculoAdmin(admin.ModelAdmin):
    list_display = ("patente", "marca", "modelo", "anio", "capacidad_kg")
    search_fields = ("patente", "marca", "modelo")


@admin.register(Aeronave)
class AeronaveAdmin(admin.ModelAdmin):
    list_display = ("matricula", "tipo", "capacidad_kg")
    search_fields = ("matricula", "tipo")


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ("nombre", "rut", "telefono", "email")
    search_fields = ("nombre", "rut")


@admin.register(Carga)
class CargaAdmin(admin.ModelAdmin):
    list_display = ("id", "descripcion", "peso_kg", "fragil", "cliente")
    list_filter = ("fragil",)
    search_fields = ("descripcion",)
    autocomplete_fields = ("cliente",)


@admin.register(Ruta)
class RutaAdmin(admin.ModelAdmin):
    list_display = ("origen", "destino", "distancia_km")
    search_fields = ("origen", "destino")


@admin.register(Conductor)
class ConductorAdmin(admin.ModelAdmin):
    list_display = ("nombre", "licencia", "vehiculo")
    search_fields = ("nombre", "licencia")
    autocomplete_fields = ("vehiculo",)


@admin.register(Piloto)
class PilotoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "licencia_vuelo", "aeronave")
    search_fields = ("nombre", "licencia_vuelo")
    autocomplete_fields = ("aeronave",)


@admin.register(Despacho)
class DespachoAdmin(admin.ModelAdmin):
    list_display = ("id", "fecha_creacion", "estado", "ruta", "carga", "vehiculo", "aeronave")
    list_filter = ("estado",)
    autocomplete_fields = ("ruta", "carga", "vehiculo", "aeronave", "conductor", "piloto")
