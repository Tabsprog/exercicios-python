# Gestor de Tarefas CLI (Python)

Aplicação de linha de comandos em Python para gerir tarefas com persistência local em `tarefas.json`.

## Funcionalidades
- Adicionar tarefas com ID incremental e datas (`createdAt` / `updatedAt`).
- Listar todas as tarefas ou filtrar por estado (`pendente`, `em-andamento`, `concluida`).
- Atualizar a descrição de uma tarefa pelo ID.
- Alterar o estado (`marcar-em-andamento`, `marcar-concluida`).
- Excluir tarefas pelo ID.
- Tratamento de erros para argumentos inválidos, IDs não numéricos e falhas de leitura/escrita JSON.

## Como executar (Windows / PowerShell)
Se o comando `python` abrir a Microsoft Store devido ao alias do Windows, usa o executável completo:

```powershell
$py = "C:\Users\tabit\AppData\Local\Python\pythoncore-3.15-64\python.exe"

& $py main.py adicionar "Estudar Python"
& $py main.py listar
& $py main.py atualizar 1 "Estudar Python e JSON"
& $py main.py marcar-em-andamento 1
& $py main.py marcar-concluida 1
& $py main.py listar concluida
& $py main.py excluir 1
```