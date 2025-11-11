from django.db import models

# ---------- Catálogos / Entidades base ----------

class Vehiculo(models.Model):
    patente = models.CharField(max_length=15, unique=True)
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    anio = models.PositiveIntegerField(null=True, blank=True)
    capacidad_kg = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    class Meta:
        ordering = ["patente"]

    def __str__(self):
        return f"{self.patente} - {self.marca} {self.modelo}"


class Aeronave(models.Model):
    matricula = models.CharField(max_length=20, unique=True)
    tipo = models.CharField(max_length=50)  # ej: Carga ligera, Helicóptero, etc.
    capacidad_kg = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    class Meta:
        ordering = ["matricula"]

    def __str__(self):
        return f"{self.matricula} - {self.tipo}"


class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    rut = models.CharField(max_length=20, unique=True)
    direccion = models.CharField(max_length=200, blank=True)
    telefono = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)

    class Meta:
        ordering = ["nombre"]

    def __str__(self):
        return f"{self.nombre} ({self.rut})"


class Carga(models.Model):
    descripcion = models.CharField(max_length=200)
    peso_kg = models.DecimalField(max_digits=10, decimal_places=2)
    fragil = models.BooleanField(default=False)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name="cargas")

    class Meta:
        ordering = ["-id"]

    def __str__(self):
        return f"Carga #{self.id} - {self.descripcion}"


class Ruta(models.Model):
    origen = models.CharField(max_length=100)
    destino = models.CharField(max_length=100)
    distancia_km = models.DecimalField(max_digits=8, decimal_places=2)
    # La ruta no obliga a elegir medio aquí; se define en el Despacho
    notas = models.TextField(blank=True)

    class Meta:
        ordering = ["origen", "destino"]
        constraints = [
            models.CheckConstraint(
                check=~models.Q(origen=models.F("destino")),
                name="ruta_origen_distinto_destino",
                violation_error_message="El origen y destino no pueden ser iguales.",
            )
        ]

    def __str__(self):
        return f"{self.origen} → {self.destino}"


class Conductor(models.Model):
    nombre = models.CharField(max_length=100)
    licencia = models.CharField(max_length=20, unique=True)
    telefono = models.CharField(max_length=20, blank=True)
    vehiculo = models.ForeignKey(
        Vehiculo, on_delete=models.SET_NULL, null=True, blank=True, related_name="conductores"
    )

    class Meta:
        ordering = ["nombre"]

    def __str__(self):
        return f"{self.nombre} - Lic: {self.licencia}"


class Piloto(models.Model):
    nombre = models.CharField(max_length=100)
    licencia_vuelo = models.CharField(max_length=20, unique=True)
    telefono = models.CharField(max_length=20, blank=True)
    aeronave = models.ForeignKey(
        Aeronave, on_delete=models.SET_NULL, null=True, blank=True, related_name="pilotos"
    )

    class Meta:
        ordering = ["nombre"]

    def __str__(self):
        return f"{self.nombre} - Lic Vuelo: {self.licencia_vuelo}"


# ---------- Operación ----------

class Despacho(models.Model):
    ESTADOS = [
        ("PENDIENTE", "Pendiente"),
        ("EN_RUTA", "En ruta"),
        ("COMPLETADO", "Completado"),
        ("CANCELADO", "Cancelado"),
    ]

    fecha_creacion = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=20, choices=ESTADOS, default="PENDIENTE")
    ruta = models.ForeignKey(Ruta, on_delete=models.PROTECT, related_name="despachos")
    carga = models.ForeignKey(Carga, on_delete=models.PROTECT, related_name="despachos")

    # Selecciona un medio de transporte (uno de los dos, opcionales pero al menos uno se valida con clean)
    vehiculo = models.ForeignKey(
        Vehiculo, on_delete=models.SET_NULL, null=True, blank=True, related_name="despachos"
    )
    aeronave = models.ForeignKey(
        Aeronave, on_delete=models.SET_NULL, null=True, blank=True, related_name="despachos"
    )

    # Personal asignado
    conductor = models.ForeignKey(
        Conductor, on_delete=models.SET_NULL, null=True, blank=True, related_name="despachos"
    )
    piloto = models.ForeignKey(
        Piloto, on_delete=models.SET_NULL, null=True, blank=True, related_name="despachos"
    )

    observaciones = models.TextField(blank=True)

    class Meta:
        ordering = ["-fecha_creacion"]

    def __str__(self):
        return f"Despacho #{self.id} - {self.ruta} - {self.estado}"

    def clean(self):
        # Validación: elegir al menos un medio (vehículo o aeronave) y coherencia de personal
        from django.core.exceptions import ValidationError
        if not self.vehiculo and not self.aeronave:
            raise ValidationError("Debe seleccionar Vehículo o Aeronave.")
        if self.vehiculo and self.piloto:
            raise ValidationError("Si usa Vehículo, no asigne Piloto.")
        if self.aeronave and self.conductor:
            raise ValidationError("Si usa Aeronave, no asigne Conductor.")
