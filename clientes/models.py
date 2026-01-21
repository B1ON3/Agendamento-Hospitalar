from django.db import models

class cliente(models.Model):
    idCliente = models.AutoField(primary_key=True)
    nome = models.CharField(max_length=50)
    email = models.EmailField(max_length=100, unique=True)

    def __str__(self):
        return f"{self.nome}"