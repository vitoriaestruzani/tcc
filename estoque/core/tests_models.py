from django.test import TestCase
from .models import Fornecedor, Produto, Movimentacao


class FornecedorModelTest(TestCase):

    def test_criacao_fornecedor(self):
        fornecedor = Fornecedor.objects.create(
            nome='Fornecedor XPTO',
            telefone='11999999999',
            email='contato@xpto.com'
        )
        self.assertEqual(fornecedor.nome, 'Fornecedor XPTO')

    def test_str_representation(self):
        fornecedor = Fornecedor.objects.create(nome='Fornecedor Teste')
        self.assertEqual(str(fornecedor), 'Fornecedor Teste')


class ProdutoModelTest(TestCase):

    def setUp(self):
        self.fornecedor = Fornecedor.objects.create(nome='Fornecedor ABC')

    def test_criacao_produto(self):
        produto = Produto.objects.create(
            nome='Produto Teste',
            fornecedor=self.fornecedor,
            quantidade=10
        )
        self.assertEqual(produto.nome, 'Produto Teste')
        self.assertEqual(produto.quantidade, 10)
        self.assertEqual(produto.fornecedor.nome, 'Fornecedor ABC')

    def test_str_representation(self):
        produto = Produto.objects.create(
            nome='Produto ABC',
            fornecedor=self.fornecedor
        )
        self.assertEqual(str(produto), 'Produto ABC')


class MovimentacaoModelTest(TestCase):

    def setUp(self):
        self.fornecedor = Fornecedor.objects.create(nome='Fornecedor XYZ')
        self.produto = Produto.objects.create(
            nome='Produto XYZ',
            fornecedor=self.fornecedor
        )

    def test_criacao_movimentacao(self):
        mov = Movimentacao.objects.create(
            produto=self.produto,
            tipo='E',
            quantidade=5
        )
        self.assertEqual(mov.produto.nome, 'Produto XYZ')
        self.assertEqual(mov.tipo, 'E')
        self.assertEqual(mov.quantidade, 5)

    def test_str_representation(self):
        mov = Movimentacao.objects.create(
            produto=self.produto,
            tipo='S',
            quantidade=3
        )
        self.assertEqual(str(mov), 'Saída - Produto XYZ')
