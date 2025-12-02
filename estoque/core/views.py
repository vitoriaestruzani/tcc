from django.shortcuts import render, redirect, get_object_or_404
from .models import Fornecedor, Produto, Movimentacao
from django.shortcuts import render

def home(request):
    return render(request, "core/home.html")  # criaremos esse template


# -----------------------------
# FORNECEDORES
# -----------------------------
def fornecedores_list(request):
    fornecedores = Fornecedor.objects.all()
    return render(request, 'fornecedores/listar.html', {'fornecedores': fornecedores})

def fornecedor_create(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        telefone = request.POST.get('telefone')
        email = request.POST.get('email')
        Fornecedor.objects.create(nome=nome, telefone=telefone, email=email)
        return redirect('fornecedores_list')
    return render(request, 'fornecedores/form.html')

def fornecedor_update(request, id):
    fornecedor = get_object_or_404(Fornecedor, id=id)
    if request.method == 'POST':
        fornecedor.nome = request.POST.get('nome')
        fornecedor.telefone = request.POST.get('telefone')
        fornecedor.email = request.POST.get('email')
        fornecedor.save()
        return redirect('fornecedores_list')
    return render(request, 'fornecedores/form.html', {'fornecedor': fornecedor})

def fornecedor_delete(request, id):
    fornecedor = get_object_or_404(Fornecedor, id=id)
    fornecedor.delete()
    return redirect('fornecedores_list')


# -----------------------------
# PRODUTOS
# -----------------------------
def produtos_list(request):
    produtos = Produto.objects.all()
    return render(request, 'produtos/listar.html', {'produtos': produtos})

def produto_create(request):
    fornecedores = Fornecedor.objects.all()
    if request.method == 'POST':
        nome = request.POST.get('nome')
        fornecedor_id = request.POST.get('fornecedor')
        quantidade = request.POST.get('quantidade', 0)
        fornecedor = Fornecedor.objects.get(id=fornecedor_id)
        Produto.objects.create(nome=nome, fornecedor=fornecedor, quantidade=quantidade)
        return redirect('produtos_list')
    return render(request, 'produtos/form.html', {'fornecedores': fornecedores})

def produto_update(request, id):
    produto = get_object_or_404(Produto, id=id)
    fornecedores = Fornecedor.objects.all()
    if request.method == 'POST':
        produto.nome = request.POST.get('nome')
        produto.fornecedor_id = request.POST.get('fornecedor')
        produto.quantidade = request.POST.get('quantidade')
        produto.save()
        return redirect('produtos_list')
    return render(request, 'produtos/form.html', {'produto': produto, 'fornecedores': fornecedores})

def produto_delete(request, id):
    produto = get_object_or_404(Produto, id=id)
    produto.delete()
    return redirect('produtos_list')


# -----------------------------
# MOVIMENTAÇÕES
# -----------------------------
def movimentacoes_list(request):
    movimentacoes = Movimentacao.objects.all()
    return render(request, 'movimentacoes/listar.html', {'movimentacoes': movimentacoes})


def movimentacao_create(request):
    produtos = Produto.objects.all()
    if request.method == 'POST':
        produto_id = request.POST.get('produto')
        tipo = request.POST.get('tipo')
        quantidade = int(request.POST.get('quantidade'))

        produto = Produto.objects.get(id=produto_id)

        # Atualiza estoque
        if tipo == 'E':
            produto.quantidade += quantidade
        elif tipo == 'S':
            produto.quantidade -= quantidade

        produto.save()

        Movimentacao.objects.create(
            produto=produto,
            tipo=tipo,
            quantidade=quantidade
        )

        return redirect('movimentacoes_list')

    return render(request, 'movimentacoes/form.html', {'produtos': produtos})
