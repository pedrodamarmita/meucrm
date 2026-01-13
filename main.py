main.py
# mini_crm.py - Um CRM bem simples em Python
import json
import os
from datetime import datetime

ARQUIVO = "clientes.json"

def carregar_clientes():
    if not os.path.exists(ARQUIVO):
        return []
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

def salvar_clientes(clientes):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(clientes, f, ensure_ascii=False, indent=4)

def adicionar_cliente():
    clientes = carregar_clientes()
    
    nome = input("Nome completo: ").strip()
    email = input("E-mail: ").strip()
    telefone = input("Telefone (opcional): ").strip()
    empresa = input("Empresa (opcional): ").strip()
    
    # Verifica se já existe
    for c in clientes:
        if c["email"].lower() == email.lower():
            print("→ Este e-mail já está cadastrado!")
            return
    
    novo_cliente = {
        "nome": nome,
        "email": email,
        "telefone": telefone,
        "empresa": empresa,
        "data_cadastro": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "interacoes": []
    }
    
    clientes.append(novo_cliente)
    salvar_clientes(clientes)
    print(f"\nCliente {nome} cadastrado com sucesso! ✓\n")

def adicionar_interacao():
    clientes = carregar_clientes()
    if not clientes:
        print("Nenhum cliente cadastrado ainda.\n")
        return
    
    email = input("Digite o e-mail do cliente: ").strip()
    cliente = None
    for c in clientes:
        if c["email"].lower() == email.lower():
            cliente = c
            break
    
    if not cliente:
        print("Cliente não encontrado.\n")
        return
    
    nota = input("Descreva a interação (reunião, ligação, e-mail, etc): ").strip()
    if nota:
        interacao = {
            "data": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "nota": nota
        }
        cliente["interacoes"].append(interacao)
        salvar_clientes(clientes)
        print("Interação registrada! ✓\n")
    else:
        print("Nenhuma interação foi salva (texto vazio).\n")

def listar_clientes():
    clientes = carregar_clientes()
    if not clientes:
        print("Ainda não há clientes cadastrados.\n")
        return
    
    print("\n" + "═"*60)
    print(f"Total de clientes: {len(clientes)}")
    print("═"*60)
    
    for c in clientes:
        print(f"Nome.......: {c['nome']}")
        print(f"E-mail.....: {c['email']}")
        print(f"Telefone...: {c['telefone'] or '—'}")
        print(f"Empresa....: {c['empresa'] or '—'}")
        print(f"Cadastrado.: {c['data_cadastro']}")
        print(f"Interações.: {len(c['interacoes'])}")
        print("─"*60)

def buscar_cliente():
    termo = input("Digite nome ou e-mail (ou parte dele): ").strip().lower()
    if not termo:
        print("Digite algo para buscar.\n")
        return
    
    clientes = carregar_clientes()
    encontrados = []
    
    for c in clientes:
        if termo in c["nome"].lower() or termo in c["email"].lower():
            encontrados.append(c)
    
    if not encontrados:
        print("Nenhum cliente encontrado com esse termo.\n")
        return
    
    print(f"\nEncontrado(s) {len(encontrados)} cliente(s):\n")
    for c in encontrados:
        print(f"→ {c['nome']}  |  {c['email']}")
        if c["interacoes"]:
            print("  Última interação:")
            ultima = c["interacoes"][-1]
            print(f"  {ultima['data']} → {ultima['nota'][:60]}{'...' if len(ultima['nota']) > 60 else ''}")
        print()

def mostrar_interacoes():
    clientes = carregar_clientes()
    email = input("E-mail do cliente: ").strip().lower()
    
    cliente = next((c for c in clientes if c["email"].lower() == email), None)
    if not cliente:
        print("Cliente não encontrado.\n")
        return
    
    print(f"\nInterações de {cliente['nome']} ({cliente['email']})")
    print("═"*60)
    
    if not cliente["interacoes"]:
        print("Ainda não há interações registradas.\n")
        return
    
    for i, inter in enumerate(cliente["interacoes"], 1):
        print(f"#{i}  {inter['data']}")
        print(f"   {inter['nota']}")
        print("─"*60)

def menu():
    while True:
        print("\n" + "═"*40)
        print("          MINI CRM - Básico")
        print("═"*40)
        print("1. Adicionar novo cliente")
        print("2. Adicionar interação / anotação")
        print("3. Listar todos os clientes")
        print("4. Buscar cliente")
        print("5. Ver histórico de interações")
        print("0. Sair")
        
        op = input("\n→ Escolha: ").strip()
        
        if op == "1":
            adicionar_cliente()
        elif op == "2":
            adicionar_interacao()
        elif op == "3":
            listar_clientes()
        elif op == "4":
            buscar_cliente()
        elif op == "5":
            mostrar_interacoes()
        elif op in ["0", "sair", "q", "exit"]:
            print("Até mais! 👋\n")
            break
        else:
            print("Opção inválida.\n")

if __name__ == "__main__":
    print("Mini CRM - versão simplificada 2025/2026")
    menu()
