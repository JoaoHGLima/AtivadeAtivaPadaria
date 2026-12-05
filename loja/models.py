from django.db import models


class Categoria(models.Model):
    nome = models.CharField(max_length=60)          

    def __str__(self):
        return self.nome                            


class Produto(models.Model):
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True)        
    preco = models.DecimalField(max_digits=8, decimal_places=2)   
    disponivel = models.BooleanField(default=True)  

    def __str__(self):
        return self.nome


class Pedido(models.Model):
    TIPOS = [('retirada', 'Retirada na padaria'), ('entrega', 'Entrega')]

    nome = models.CharField(max_length=100)
    telefone = models.CharField(max_length=20)
    tipo = models.CharField(max_length=10, choices=TIPOS, default='retirada')
    endereco = models.CharField(max_length=200, blank=True)   
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    criado_em = models.DateTimeField(auto_now_add=True)       

    def __str__(self):
        return f'Pedido #{self.id} - {self.nome}'


class ItemPedido(models.Model):
    pedido = models.ForeignKey(Pedido, related_name='itens', on_delete=models.CASCADE)
    produto = models.ForeignKey(Produto, on_delete=models.PROTECT)
    quantidade = models.PositiveIntegerField()
    preco_unitario = models.DecimalField(max_digits=8, decimal_places=2)

    def subtotal(self):
        return self.quantidade * self.preco_unitario