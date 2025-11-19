from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

# Modelo básico de Autor
class Autor(models.Model):
    autorid = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    nacionalidad = models.CharField(max_length=100)
    fechanacimiento = models.DateField()
    bibliografia = models.TextField()
    paginaweb = models.URLField(max_length=255, blank=True, null=True)
    
    def __str__(self):
        return f"{self.nombre} {self.apellido}"
    
    class Meta:
        verbose_name = "Autor"
        verbose_name_plural = "Autores"

# Modelo básico de Editorial
class Editorial(models.Model):
    editorialid = models.AutoField(primary_key=True)
    nombreeditorial = models.CharField(max_length=255, unique=True)
    direccion = models.CharField(max_length=255)
    telefono = models.CharField(max_length=20)
    emailcontacto = models.EmailField(max_length=255)
    sitioweb = models.URLField(max_length=255, blank=True, null=True)
    paisorigen = models.CharField(max_length=50)
    
    def __str__(self):
        return self.nombreeditorial
    
    class Meta:
        verbose_name = "Editorial"
        verbose_name_plural = "Editoriales"

# Modelo básico de Libro
class Libro(models.Model):
    GENEROS = [
        ('FIC', 'Ficción'),
        ('ROM', 'Romance'),
        ('TER', 'Terror'),
        ('CIE', 'Ciencia Ficción'),
        ('FAN', 'Fantasía'),
        ('HIS', 'Histórico'),
        ('BIO', 'Biografía'),
        ('INF', 'Infantil'),
    ]
    
    libroid = models.AutoField(primary_key=True)
    titulo = models.CharField(max_length=255)
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE)
    editorial = models.ForeignKey(Editorial, on_delete=models.CASCADE)
    isbn = models.CharField(max_length=17, unique=True)
    anioPublicacion = models.IntegerField()
    genero = models.CharField(max_length=100, choices=GENEROS)
    precioventa = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    
    def __str__(self):
        return self.titulo
    
    class Meta:
        verbose_name = "Libro"
        verbose_name_plural = "Libros"

# Modelo básico de Cliente (sin relación con User por ahora)
class Cliente(models.Model):
    clienteid = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    email = models.EmailField(max_length=100, unique=True)
    telefono = models.CharField(max_length=20)
    direccion = models.CharField(max_length=255)
    fecharegistro = models.DateTimeField(default=timezone.now)
    
    def __str__(self):
        return f"{self.nombre} {self.apellido}"
    
    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"

# Modelo básico de Venta
class Venta(models.Model):
    ventaid = models.AutoField(primary_key=True)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    fechaventa = models.DateTimeField(default=timezone.now)
    montototal = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    def __str__(self):
        return f"Venta #{self.ventaid}"
    
    class Meta:
        verbose_name = "Venta"
        verbose_name_plural = "Ventas"