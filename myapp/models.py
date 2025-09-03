from django.db import models

class Cliente(models.Model):
    id_cliente = models.CharField(primary_key=True, max_length=5)
    cli_nombre = models.CharField(max_length=40, null=True, blank=True)
    cli_direccion = models.CharField(max_length=60, null=True, blank=True)
    cli_telefono = models.CharField(max_length=24, null=True, blank=True)
    cli_contacto = models.CharField(max_length=30, null=True, blank=True)
    cli_titulo_contacto = models.CharField(max_length=30, null=True, blank=True)
    cli_ciudad = models.CharField(max_length=15, null=True, blank=True)
    cli_mail = models.CharField(max_length=24, null=True, blank=True)
    cli_pais = models.CharField(max_length=15, null=True, blank=True)
    cli_codigo_postal = models.CharField(max_length=10, null=True, blank=True)

    class Meta:
        db_table = 'CLIENTE'
    
    def __str__(self):
        return self.cli_nombre or f"Cliente {self.id_cliente}"

class Empleado(models.Model):
    id_empleado = models.AutoField(primary_key=True)
    emp_nombre = models.CharField(max_length=20, null=True, blank=True)
    emp_apellido = models.CharField(max_length=10, null=True, blank=True)
    emp_titulo = models.CharField(max_length=30, null=True, blank=True)
    emp_mail = models.CharField(max_length=25, null=True, blank=True)
    emp_fechanac = models.DateField(null=True, blank=True)
    emp_fecha_contrato = models.DateField(null=True, blank=True)
    emp_direccion = models.CharField(max_length=60, null=True, blank=True)
    emp_celular = models.CharField(max_length=24, null=True, blank=True)

    class Meta:
        db_table = 'EMPLEADO'

    def __str__(self):
        return f"Empleado {self.id_empleado}"

class Orden(models.Model):
    id_orden = models.AutoField(primary_key=True)
    id_cliente = models.ForeignKey('Cliente', on_delete=models.CASCADE, to_field='id_cliente')
    id_empleado = models.ForeignKey('Empleado', on_delete=models.CASCADE, to_field='id_empleado')
    ord_fecha = models.DateField(null=True, blank=True)

    class Meta:
        db_table = 'ORDEN'

    def __str__(self):
        return f"Orden {self.id_orden}"

class Proveedor(models.Model):
    id_proveedor = models.AutoField(primary_key=True)
    prev_empresa = models.CharField(max_length=40, null=True, blank=True)
    prev_giro = models.CharField(max_length=30, null=True, blank=True)
    prev_contacto = models.CharField(max_length=30, null=True, blank=True)
    prev_direccion = models.CharField(max_length=60, null=True, blank=True)
    prev_codigo_postal = models.CharField(max_length=60, null=True, blank=True)
    prev_telefono= models.CharField(max_length=24, null=True, blank=True)

    class Meta: 
        db_table = 'PROVEEDOR'

    def __str__(self):
        return f"Proveedor {self.id_proveedor}"
