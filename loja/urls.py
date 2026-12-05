from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),                                  # endereço: /
    path('produtos/', views.produtos, name='produtos'),                 # /produtos/
    path('carrinho/', views.carrinho, name='carrinho'),                 # /carrinho/
    path('carrinho/adicionar/<int:produto_id>/', views.adicionar, name='adicionar'),
    path('carrinho/remover/<int:produto_id>/', views.remover, name='remover'),
    path('finalizar/', views.finalizar, name='finalizar'),
    path('pedido/<int:pedido_id>/sucesso/', views.sucesso, name='sucesso'),
]