from django.db import models
from clientes.models import cliente
from medicos.models import Medico

class Agenda(models.Model):
    cliente = models.ForeignKey(cliente, on_delete=models.CASCADE)
    medico = models.ForeignKey(Medico, on_delete=models.CASCADE)
    data_hora = models.DateTimeField()
    descricao = models.TextField(blank=True)

    def __str__(self):
        return f"Agendamento de {self.cliente.nome} com {self.medico.nome} em {self.data_hora}" 