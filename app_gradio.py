import gradio as gr
from supabase import Client, create_client, SupabaseException
from dotenv import load_dotenv
import os
from datetime import datetime

load_dotenv()

supabase_url = os.environ.get("SUPABASE_URL")
supabase_key = os.environ.get("SUPABASE_KEY")

supabase : Client = create_client(supabase_url,supabase_key)



def salvar_venda( data_venda, produto, preco_unitario, quantidade, 
                cliente, cidade, estado, meio_pagamento):
    """Salva os dados da venda no arquivo CSV"""
    
    try:
        # Validações básicas
        if not all([produto, preco_unitario, quantidade, cliente, cidade, estado, meio_pagamento]):
            return "❌ Erro: Todos os campos obrigatórios devem ser preenchidos!", "", ""
        
        if preco_unitario <= 0 or quantidade <= 0:
            return "❌ Erro: Preço e quantidade devem ser maiores que zero!", "", ""
        
        # Converte data de DD-MM-AA para YYYY-MM-DD para salvar no CSV
        try:
            data_obj = datetime.strptime(data_venda, "%d-%m-%y")
            data_venda_formatada = data_obj.strftime("%Y-%m-%dT00:00:00Z")
        except ValueError:
            return "❌ Erro: Data deve estar no formato DD-MM-AA!", "", ""
        
        # Calcula valor total
        valor_total = preco_unitario * quantidade
        data_registro = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Salva no arquivo
        #dados_venda = [id_transacao, data_venda_formatada, produto, preco_unitario, 
         #             quantidade, cliente, cidade, estado, meio_pagamento, 
          #            valor_total, data_registro]
        
       # with open(ARQUIVO_DADOS, 'a', newline='', encoding='utf-8') as file:
        #    writer = csv.writer(file)
         #   writer.writerow(dados_venda)
        
        response = supabase.table("vendas").insert({
            "cliente":cliente,
            "produto":produto,
            "quantidade":quantidade,
            "valor_unitario":preco_unitario,
            "valor_total":valor_total,
            "data_venda":data_venda_formatada,
            "cidade":cidade,
            "estado":estado,
            "pagamento":meio_pagamento
        }).select("id, data_venda").execute()

        if len(response.data) <= 0:
            raise SupabaseException("error no Insert da tabela vendas")
        novo_id = ''
        data = response.data

        for json in data:
            if  isinstance(json,dict) and ("id" in json.keys()):
                novo_id = json["id"]
                break
 
        

    
        # Mensagem de sucesso
        sucesso = f"""
✅ **Venda registrada com sucesso!**

**Id:** {novo_id}
**Cliente:** {cliente}
**Produto:** {produto}
**Quantidade:** {quantidade} unidades
**Valor Unitário:** R$ {preco_unitario:.2f}
**Valor Total:** R$ {valor_total:.2f}
**Data:** {data_venda}
**Cidade/Estado:** {cidade}/{estado}
**Pagamento:** {meio_pagamento}
"""
        
        # Novo ID para próxima venda
        #novo_id = gerar_id_transacao()
        
        return sucesso, novo_id, datetime.now().strftime("%d-%m-%y")
        
    except Exception as e:
        return f"❌ Erro ao salvar: {str(e)}", "", ""

def limpar_formulario():
    """Limpa todos os campos do formulário"""
    novo_id = 0
    data_hoje = datetime.now().strftime("%d-%m-%y")
    
    return (novo_id, data_hoje, "", 0, 0, "", "", None, None, 
            "Formulário limpo! Pronto para nova venda.")

# def carregar_dados_salvos():
#     """Carrega e exibe os dados salvos"""
#     try:
#         if os.path.exists(ARQUIVO_DADOS):
#             df = pd.read_csv(ARQUIVO_DADOS)
#             if len(df) > 0:
#                 return df
#             else:
#                 return pd.DataFrame({"Mensagem": ["Nenhuma venda registrada ainda."]})
#         else:
#             return pd.DataFrame({"Mensagem": ["Arquivo não encontrado."]})
#     except Exception as e:
#         return pd.DataFrame({"Erro": [str(e)]})

# Inicializa o arquivo
#inicializar_arquivo()

# Interface Gradio
with gr.Blocks(title="📱 Registro de Vendas Mobile", theme=gr.themes.Soft()) as app:
    
    gr.Markdown("""
    # 📱 Sistema de Registro de Vendas
    ## Acessórios para Smartphones
    
    Preencha os dados da venda abaixo:
    """)
    
    with gr.Row():
        with gr.Column(scale=2):
            gr.Markdown("### 📝 Dados da Transação")
            
            with gr.Row():
                id_transacao = gr.Textbox(
                    label="ID da Transação",
                    value= 0,
                    interactive=False,
                    scale=2
                )
                data_venda = gr.Textbox(
                    label="Data da Venda",
                    value=datetime.now().strftime("%d-%m-%y"),
                    placeholder="DD-MM-AA",
                    scale=1
                )
            
            gr.Markdown("### 🛍️ Dados do Produto")
            
            produto = gr.Textbox(
                label="Nome do Produto",
                placeholder="Ex: Capinha iPhone 15, Carregador USB-C...",
                lines=1
            )
            
            with gr.Row():
                preco_unitario = gr.Number(
                    label="Preço Unitário (R$)",
                    placeholder="29.90",
                    minimum=0.01,
                    scale=1
                )
                quantidade = gr.Number(
                    label="Quantidade",
                    placeholder="1",
                    minimum=1,
                    precision=0,
                    scale=1
                )
            
            gr.Markdown("### 👤 Dados do Cliente")
            
            cliente = gr.Textbox(
                label="Nome do Cliente",
                placeholder="João Silva",
                lines=1
            )
            
            with gr.Row():
                cidade = gr.Textbox(
                    label="Cidade",
                    placeholder="São Paulo",
                    scale=2
                )
                estado = gr.Dropdown(
                    label="Estado",
                    choices=["AC", "AL", "AP", "AM", "BA", "CE", "DF", "ES", "GO", 
                            "MA", "MT", "MS", "MG", "PA", "PB", "PR", "PE", "PI", 
                            "RJ", "RN", "RS", "RO", "RR", "SC", "SP", "SE", "TO"],
                    scale=1
                )
            
            meio_pagamento = gr.Dropdown(
                label="Meio de Pagamento",
                choices=["Cartão de Crédito", "Cartão de Débito", "PIX", 
                        "Dinheiro", "Boleto", "Transferência"]
            )
            
        with gr.Column(scale=1):
            gr.Markdown("### 💡 Dicas")
            gr.Markdown("""
            **Campos Obrigatórios:**
            - Nome do Produto
            - Preço Unitário
            - Quantidade
            - Nome do Cliente
            - Cidade
            - Estado
            - Meio de Pagamento
            
            **Formatos:**
            - Data: DD-MM-AA
            - Preço: Use ponto para decimais
            - Quantidade: Apenas números inteiros
            """)
    
    gr.Markdown("---")
    
    with gr.Row():
        btn_salvar = gr.Button("💾 Registrar Venda", variant="primary", size="lg", scale=2)
        btn_limpar = gr.Button("🗑️ Limpar Formulário", variant="secondary", size="lg", scale=1)
    
    with gr.Row():
        resultado = gr.Markdown(label="Resultado", value="Preencha os dados e clique em 'Registrar Venda'")
    
    # Eventos dos botões
    btn_salvar.click(
        fn=salvar_venda,
        inputs=[ data_venda, produto, preco_unitario, quantidade, 
               cliente, cidade, estado, meio_pagamento],
        outputs=[resultado, id_transacao, data_venda]
    )
    
    btn_limpar.click(
        fn=limpar_formulario,
        outputs=[id_transacao, data_venda, produto, preco_unitario, quantidade, 
                cliente, cidade, estado, meio_pagamento, resultado]
    )

# Configura o app
if __name__ == "__main__":
    app.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=True,
        inbrowser=True
    )
