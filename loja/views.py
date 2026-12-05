from decimal import Decimal
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from .models import Categoria, Produto, Pedido, ItemPedido
from .forms import PedidoForm


def home(request):
    destaques = Produto.objects.filter(disponivel=True)[:4]
    return render(request, 'home.html', {'destaques': destaques})


def produtos(request):
    categorias = Categoria.objects.all()
    lista = Produto.objects.filter(disponivel=True)
    cat_id = request.GET.get('categoria')      
    if cat_id:
        lista = lista.filter(categoria_id=cat_id)
    return render(request, 'produtos.html', {'produtos': lista, 'categorias': categorias})


def _itens_carrinho(request):
    carrinho = request.session.get('carrinho', {})
    itens, total = [], Decimal('0')
    for pid, qtd in carrinho.items():
        produto = Produto.objects.filter(pk=pid).first()
        if produto:
            subtotal = produto.preco * qtd
            total += subtotal
            itens.append({'produto': produto, 'quantidade': qtd, 'subtotal': subtotal})
    return itens, total


@require_POST
def adicionar(request, produto_id):
    carrinho = request.session.get('carrinho', {})
    chave = str(produto_id)                     
    carrinho[chave] = carrinho.get(chave, 0) + 1    
    request.session['carrinho'] = carrinho
    return redirect('carrinho')                 


@require_POST
def remover(request, produto_id):
    carrinho = request.session.get('carrinho', {})
    carrinho.pop(str(produto_id), None)         
    request.session['carrinho'] = carrinho
    return redirect('carrinho')


def carrinho(request):
    itens, total = _itens_carrinho(request)
    return render(request, 'carrinho.html', {'itens': itens, 'total': total})


def finalizar(request):
    itens, total = _itens_carrinho(request)
    if not itens:                               
        return redirect('produtos')

    if request.method == 'POST':                
        form = PedidoForm(request.POST)
        if form.is_valid():                     
            pedido = form.save(commit=False)    
            pedido.total = total
            pedido.save()                       
            for i in itens:                     
                ItemPedido.objects.create(
                    pedido=pedido,
                    produto=i['produto'],
                    quantidade=i['quantidade'],
                    preco_unitario=i['produto'].preco,
                )
            request.session['carrinho'] = {}    
            return redirect('sucesso', pedido_id=pedido.id)
    else:                                       
        form = PedidoForm()
    return render(request, 'finalizar.html', {'form': form, 'itens': itens, 'total': total})


def sucesso(request, pedido_id):
    pedido = get_object_or_404(Pedido, pk=pedido_id)   
    return render(request, 'sucesso.html', {'pedido': pedido})