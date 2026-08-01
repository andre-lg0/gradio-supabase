# Arquivo para salvar os dados
ARQUIVO_DADOS = "dados_vendas.csv"


def inicializar_arquivo():
    """Cria o arquivo CSV se não existir"""
    if not os.path.exists(ARQUIVO_DADOS):
        cabecalho = ['ID_Transacao', 'Data_Venda', 'Produto', 'Preco_Unitario', 
                    'Quantidade', 'Cliente', 'Cidade', 'Estado', 'Meio_Pagamento', 
                    'Valor_Total', 'Data_Registro']
        
        with open(ARQUIVO_DADOS, 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(cabecalho)



def gerar_id_transacao():
    """Gera um ID único para a transação"""
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    return f"T{timestamp}"            