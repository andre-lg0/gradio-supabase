import tkinter as tk
from tkinter import ttk
from supabase import create_client, Client
from dotenv import load_dotenv
import os

load_dotenv()

url = os.getenv("SUPABASE_URL","")
key = os.getenv("SUPABASE_KEY","")

supabase = create_client(url,key)

def carregar_dados(filtro="",busca_estado="",busca_cidade=""):
 
 tabela.delete(*tabela.get_children())

 consulta = supabase.table("vendas").select("*")

 if not busca_estado == "N/A" and  busca_estado:
    consulta  = consulta.eq("estado",busca_estado)

 if busca_cidade:
    consulta = consulta.ilike("cidade",f"%{busca_cidade}%")

 if filtro:
    consulta = consulta.ilike("produto", f"%{filtro}%")

 
 resposta = consulta.execute()

 for venda in resposta.data:
    if not isinstance(venda,dict):
       break

    tabela.insert("", "end", values=(
    venda["id"], venda["produto"], venda["quantidade"],
    venda["valor_unitario"], venda["cliente"], venda["data_venda"]
    ))

    global estado
    estado.set("N/A")



janela = tk.Tk()

janela.title("Consulta de Vendas — Supabase")
janela.geometry("760x420")

topo = ttk.Frame(janela)
topo.pack(fill="x", padx=10, pady=10)

ttk.Label(topo, text="Produto").pack(side="left", padx=(0,8))
campo_busca = ttk.Entry(topo, width=30)
campo_busca.pack(side="left", padx=(2, 8)
                 )



colunas = ("id", "produto", "quantidade", "valor_unitario", "cliente", 
"data_venda")

estados_uf = (
    "N/A","AC", "AL", "AM", "AP", "BA", "CE", "DF", "ES", "GO",
    "MA", "MG", "MS", "MT", "PA", "PB", "PE", "PI", "PR",
    "RJ", "RN", "RO", "RR", "RS", "SC", "SE", "SP", "TO"
)
ttk.Label(topo, text="Estados: ").pack(side="left",padx=(2,8))
estado = tk.StringVar(topo)
estado.set("N/A")
drop_menu = ttk.OptionMenu(topo,estado,*estados_uf).pack(side="left", padx=(6,8))

ttk.Label(topo,text="Cidades: ").pack(side="left", padx=(0,8))
cidade = ttk.Entry(topo,width=30)
cidade.pack(side="left",padx=(2,8))

btn_buscar = ttk.Button(topo, text="Consultar",
 command=lambda: carregar_dados(campo_busca.get(), estado.get(), busca_cidade=cidade.get()))
btn_buscar.pack(side="left", padx=(0, 8))

btn_atualizar = ttk.Button(topo, text="Atualizar lista",
 command=lambda: carregar_dados())
btn_atualizar.pack(side="left")

tabela = ttk.Treeview(janela, columns=colunas, show="headings")
for coluna in colunas:
    tabela.heading(coluna, text=coluna.capitalize())

tabela.pack(fill="both", expand=True, padx=10, pady=(0, 10))

carregar_dados()
janela.mainloop()