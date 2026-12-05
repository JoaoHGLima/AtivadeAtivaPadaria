from django.contrib import admin
from .models import Categoria, Produto, Pedido, ItemPedido


class ItemInline(admin.TabularInline):
    model = ItemPedido
    extra = 0          


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'tipo', 'total', 'criado_em')   
    inlines = [ItemInline]


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'categoria', 'preco', 'disponivel')


admin.site.register(Categoria)