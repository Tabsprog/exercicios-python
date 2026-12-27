import sys
import json
from pathlib import Path
from datetime import datetime

arquivo_tarefas = Path("tarefas.json")

def carregar_tarefas(): 
    if arquivo_tarefas.exists(): 
        try: 
            with open(arquivo_tarefas, "r", encoding="utf-8") as f: 
                return json.load(f) 
        except json.JSONDecodeError: 
            return [] 
    return [] 

def guardar_tarefas(tarefas):
    try:
        with open(arquivo_tarefas, "w", encoding="utf-8") as f:
            json.dump(tarefas, f, indent=4, ensure_ascii=False)
    except OSError as erro:
        print(f"Erro ao salvar 'tarefas.json': {erro}")

def main(): 
    if len(sys.argv) < 2: 
        print("Uso: python main.py <comando> [argumentos]")
        sys.exit(1) 

    comando = sys.argv[1] 

    if comando == "adicionar": 
        if len(sys.argv) < 3: 
            print('Uso: python main.py adicionar "Descrição da tarefa"')
            sys.exit(1)

        tarefas = carregar_tarefas() 
        novo_id = max((t["id"] for t in tarefas), default=0) + 1 
        agora = datetime.now().isoformat() 

        nova_tarefa = { 
            "id": novo_id,
            "descricao": sys.argv[2],
            "estado": "pendente",
            "createdAt": agora,
            "updatedAt": agora,
        }

        tarefas.append(nova_tarefa) 
        guardar_tarefas(tarefas) 
        print(f"Tarefa adicionada com ID {novo_id}.")

    elif comando == "listar":
        tarefas = carregar_tarefas()
        estados_validos = {"pendente", "em-andamento", "concluida"}

        if len(sys.argv) >= 3:
            estado_filtro = sys.argv[2]
            if estado_filtro not in estados_validos:
                print("Estado inválido. Use: pendente, em-andamento ou concluida.")
                return
            tarefas = [t for t in tarefas if t.get("estado", "pendente") == estado_filtro]

        if not tarefas:
            print("Nenhuma tarefa encontrada.")
            return

        for tarefa in tarefas:
         estado = tarefa.get("estado", "pendente")
         print(f"[{tarefa['id']}] ({estado}) {tarefa['descricao']}")

    elif comando == "atualizar":
        if len(sys.argv) < 4:
            print('Uso: python main.py atualizar <id> "Nova descrição"')
            sys.exit(1)

        try:
            id_tarefa = int(sys.argv[2])
        except ValueError:
            print("Erro: o ID da tarefa precisa ser um número inteiro.")
            sys.exit(1)

        tarefas = carregar_tarefas()
        for tarefa in tarefas:
            if tarefa["id"] == id_tarefa:
                tarefa["descricao"] = sys.argv[3]
                tarefa["updatedAt"] = datetime.now().isoformat()
                guardar_tarefas(tarefas)
                print(f"Tarefa {id_tarefa} atualizada com sucesso.")
                return

        print(f"Tarefa com ID {id_tarefa} não encontrada.")

    elif comando == "excluir":
        if len(sys.argv) < 3:
            print("Uso: python main.py excluir <id>")
            sys.exit(1)

        try:
            id_tarefa = int(sys.argv[2])
        except ValueError:
            print("Erro: o ID da tarefa precisa ser um número inteiro.")
            sys.exit(1)

        tarefas = carregar_tarefas()
        tarefas_restantes = [t for t in tarefas if t["id"] != id_tarefa]

        if len(tarefas_restantes) == len(tarefas):
            print(f"Tarefa com ID {id_tarefa} não encontrada.")
            return

        guardar_tarefas(tarefas_restantes)
        print(f"Tarefa {id_tarefa} excluída com sucesso.")

    elif comando in ("marcar-em-andamento", "marcar-concluida"):
        if len(sys.argv) < 3:
            print(f"Uso: python main.py {comando} <id>")
            sys.exit(1)

        try:
            id_tarefa = int(sys.argv[2])
        except ValueError:
            print("Erro: o ID da tarefa precisa ser um número inteiro.")
            sys.exit(1)

        novo_estado = "em-andamento" if comando == "marcar-em-andamento" else "concluida"
        tarefas = carregar_tarefas()

        for tarefa in tarefas:
            if tarefa["id"] == id_tarefa:
                tarefa["estado"] = novo_estado
                tarefa["updatedAt"] = datetime.now().isoformat()
                guardar_tarefas(tarefas)
                print(f"Tarefa {id_tarefa} marcada como '{novo_estado}'.")
                return

    else:
        print(
            f"Comando '{comando}' não reconhecido. "
            "Use 'adicionar', 'listar', 'atualizar', 'excluir', "
            "'marcar-em-andamento' ou 'marcar-concluida'."
        )

    if __name__ == "__main__":
     main()
        
