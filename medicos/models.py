from django.db import models

class Medico(models.Model):
    nome = models.CharField(max_length=50),
    crm = models.CharField(max_length=20),
    especialidade = models.CharField(max_length=50),
    dataNascimento = models.DateField()
    endereco = models.CharField(max_length=255)
    email = models.EmailField(max_length=100)

    def __str__(self):
        return f"Dr(a). {self.nome}"
