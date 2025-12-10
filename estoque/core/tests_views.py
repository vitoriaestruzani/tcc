from django.test import TestCase
from django.urls import reverse
from .models import Fornecedor, Produto, Movimentacao


# ============================================
# FORNECEDORES
# ============================================
class FornecedorViewsTest(TestCase):

    def test_fornecedores_list(self):
        Fornecedor.objects.create(nome='Fornecedor 1')
        response = self.client.get(reverse('fornecedores_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Fornecedor 1')

    def test_fornecedor_create(self):
        response = self.client.post(reverse('fornecedor_create'), {
            'nome': 'Fornecedor Novo',
            'telefone': '11111111',
            'email': 'teste@exemplo.com'
        })
        self.assertEqual(response.status_code, 302)  # redirect
        self.assertEqual(Fornecedor.objects.count(), 1)

    def test_fornecedor_update(self):
        fornecedor = Fornecedor.objects.create(nome='Antigo')
        response = self.client.post(reverse('fornecedor_update', args=[fornecedor.id]), {
            'nome': 'Atualizado',
            'telefone': '',
            'email': ''
        })
        self.assertEqual(response.status_code, 302)
        fornecedor.refresh_from_db()
        self.assertEqual(fornecedor.nome, 'Atualizado')

    def test_fornecedor_delete(self):
        fornecedor = Fornecedor.objects.create(nome='Excluir')
        response = self.client.get(reverse('fornecedor_delete', args=[fornecedor.id]))
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Fornecedor.objects.count(), 0)


# ============================================
# PRODUTOS
# ============================================
class ProdutoViewsTest(TestCase):

    def setUp(self):
        self.fornecedor = Fornecedor.objects.create(nome='Fornecedor ABC')

    def test_produtos_list(self):
        Produto.objects.create(nome='Produto 1', fornecedor=self.fornecedor, quantidade=5)
        response = self.client.get(reverse('produtos_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Produto 1')

    def test_produto_create(self):
        response = self.client.post(reverse('produto_create'), {
            'nome': 'Produto Novo',
            'fornecedor': self.fornecedor.id,
            'quantidade': 10,
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Produto.objects.count(), 1)

    def test_produto_update(self):
        produto = Produto.objects.create(
            nome='Prod X', fornecedor=self.fornecedor, quantidade=1
        )
        response = self.client.post(reverse('produto_update', args=[produto.id]), {
            'nome': 'Prod Atualizado',
            'fornecedor': self.fornecedor.id,
            'quantidade': 99,
        })
        self.assertEqual(response.status_code, 302)
        produto.refresh_from_db()
        self.assertEqual(produto.nome, 'Prod Atualizado')
        self.assertEqual(produto.quantidade, 99)

    def test_produto_delete(self):
        produto = Produto.objects.create(nome='P Del', fornecedor=self.fornecedor)
        response = self.client.get(reverse('produto_delete', args=[produto.id]))
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Produto.objects.count(), 0)


# ============================================
# MOVIMENTAÇÕES
# ============================================
class MovimentacaoViewsTest(TestCase):

    def setUp(self):
        fornecedor = Fornecedor.objects.create(nome='Forn Mov')
        self.produto = Produto.objects.create(nome='Produto Mov', fornecedor=fornecedor, quantidade=10)

    def test_movimentacoes_list(self):
        Movimentacao.objects.create(produto=self.produto, tipo='E', quantidade=5)
        response = self.client.get(reverse('movimentacoes_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Entrada')

    def test_movimentacao_create_entrada(self):
        response = self.client.post(reverse('movimentacao_create'), {
            'produto': self.produto.id,
            'tipo': 'E',
            'quantidade': 5
        })
        self.assertEqual(response.status_code, 302)

        self.produto.refresh_from_db()
        self.assertEqual(self.produto.quantidade, 15)  # estoque atualizado

        self.assertEqual(Movimentacao.objects.count(), 1)

    def test_movimentacao_create_saida(self):
        response = self.client.post(reverse('movimentacao_create'), {
            'produto': self.produto.id,
            'tipo': 'S',
            'quantidade': 3
        })
        self.assertEqual(response.status_code, 302)

        self.produto.refresh_from_db()
        self.assertEqual(self.produto.quantidade, 7)

        mov = Movimentacao.objects.first()
        self.assertEqual(mov.tipo, 'S')
