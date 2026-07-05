from django.db import models

class Historico(models.Model):
    produtora = models.CharField(max_length=100)
    lancamento = models.CharField(max_length=100)
    genero = models.CharField(max_length=200)
    diretor = models.CharField(max_length=100)

    def __str__(self):
        return self.produtora


class Elenco(models.Model):
    nome = models.CharField(max_length=100)
    idade = models.IntegerField()
    profissao = models.CharField(max_length=100)
    personagem = models.CharField(max_length=100)
    imagem = models.ImageField(upload_to="app/static/app/assets/img/team")

    def __str__(self):
        return self.nome


class Sobre(models.Model):
    objetivo = models.TextField()
    desenvolvedora = models.CharField(max_length=100)
    tecnologias = models.CharField(max_length=200)

    def __str__(self):
        return self.desenvolvedora