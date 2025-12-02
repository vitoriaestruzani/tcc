from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),

    # FORNECEDORES
    path("fornecedores/", views.fornecedores_list, name="fornecedores_list"),
    path("fornecedores/novo/", views.fornecedor_create, name="fornecedor_create"),
    path("fornecedores/editar/<int:id>/", views.fornecedor_update, name="fornecedor_update"),
    path("fornecedores/excluir/<int:id>/", views.fornecedor_delete, name="fornecedor_delete"),

    # PRODUTOS
    path("produtos/", views.produtos_list, name="produtos_list"),
    path("produtos/novo/", views.produto_create, name="produto_create"),
    path("produtos/editar/<int:id>/", views.produto_update, name="produto_update"),
    path("produtos/excluir/<int:id>/", views.produto_delete, name="produto_delete"),

    # MOVIMENTAÇÕES
    path("movimentacoes/", views.movimentacoes_list, name="movimentacoes_list"),
    path("movimentacoes/nova/", views.movimentacao_create, name="movimentacao_create"),
]
