from django.shortcuts import render

from django.shortcuts import render
from datetime import datetime, date

def inicial(request):
    return render(request, 'index.html')


def cadastro(request):
    return render(request, 'cadastro.html')


def sucesso(request):

    nome = request.POST.get('nome')
    email = request.POST.get('email')
    nascimento = request.POST.get('nascimento')

    erro = None

    if len(nome) < 3:
        erro = 'O nome deve possuir pelo menos 3 caracteres.'

    elif '@' not in email:
        erro = 'O email deve conter @.'

    else:
        data_nascimento = datetime.strptime(nascimento, '%Y-%m-%d').date()

        hoje = date.today()

        idade = hoje.year - data_nascimento.year

        if (hoje.month, hoje.day) < (data_nascimento.month, data_nascimento.day):
            idade -= 1

        if idade < 18:
            erro = 'Você deve possuir 18 anos ou mais.'

    if erro:
        context = {
            'erro': erro
        }
        return render(request, 'cadastro.html', context)

    context = {
        'nome': nome,
        'email': email,
        'nascimento': nascimento,
    }

    return render(request, 'sucesso.html', context)
