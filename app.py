
# importar o que vai usa
from flask import Flask, render_template, request, redirect, url_for #importar o request para qualquer pedido;requsicao,,,assim passarei a receber pedidos
# redirect permite q eu mude de pagina,, url_forpega o link da pagina e preenche e redireciona a pessoa

app = Flask(__name__)

# banco de dados - lista

lista_tarefas = [
    "aprender html",
    "lutar MMA",
    "fazer o almoco"
]

# GET - listar, POST - cadastrar
# rotas - senai.com/aluno (senai.com; sera o dominio e aluno; nos confguramos)
# rota padrao do site:

@app.route("/", methods=['GET', 'POST' ]) #com o GET e o POST ele pode fazer o cadastro

# criar a funcao
def index():
# logica para quando a pessoa quiser cadastrar - teremos q importar mais coisas para funcionar

# se a pessoa quser cadastrarÇ
    if request.method == 'POST':
        nova_tarefa = request.form['tarefa']   # esse tarefa liga la no html o campo chamado tarefa

        # adiciona a nova tarefa na lista:        
        lista_tarefas.append(nova_tarefa)

        #redirciono para o index (recarrega a pagina)
        return redirect(url_for('index'))

# fazer a listagem de dados
    return render_template("index.html", tarefas=lista_tarefas) # html e dif de python,como vou usar o jinja2 ele cria a interface

#fazer o codigo padrao que faz executar (dar o play manualmente e rodar)
if __name__ == "__main__":
    app.run(debug=True)#este ajuda achar o erro no problema

# criar uma pasta tamplates e vai la na pasta criar o index.html

