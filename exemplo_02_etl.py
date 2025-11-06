"""
Exemplo 2: DAG com Múltiplas Tasks (ETL Pipeline)
===================================================
Demonstra o uso do decorator em um pipeline ETL completo.

IMPORTANTE: Ajuste o import abaixo conforme sua estrutura de pastas!
"""

from datetime import datetime, timedelta
from airflow.decorators import dag, task

# ===== AJUSTE ESTE IMPORT CONFORME SUA ESTRUTURA =====
from meu_projeto.tasks.utils import suppress_stdout
# OU: from common.utils import suppress_stdout
# ======================================================

default_args = {
    'owner': 'airflow',
    'retries': 2,
    'retry_delay': timedelta(minutes=5),
}


@dag(
    dag_id='exemplo_02_etl',
    default_args=default_args,
    description='Pipeline ETL com logs suprimidos',
    schedule='0 8 * * *',  # Diariamente às 8h
    start_date=datetime(2025, 1, 1),
    catchup=False,
    tags=['exemplo', 'etl', 'utils'],
)
def exemplo_etl():
    """
    DAG que demonstra pipeline ETL completo.
    Cada etapa tem logs suprimidos.
    """
    
    @task()
    @suppress_stdout
    def extrair():
        """Extrai dados de fonte externa"""
        print("Conectando à fonte de dados...")
        print("Autenticando...")
        print("Executando query...")
        
        # Simular extração
        dados = {
            'usuarios': [f'user_{i}' for i in range(1, 1001)],
            'valores': [i * 10 for i in range(1, 1001)],
        }
        
        print(f"✅ Extraídos {len(dados['usuarios'])} registros")
        return dados
    
    @task()
    @suppress_stdout
    def transformar(dados: dict):
        """Transforma os dados extraídos"""
        print("Iniciando transformação...")
        print("Aplicando regras de negócio...")
        print("Validando integridade...")
        
        # Simular transformação
        for i, usuario in enumerate(dados['usuarios'], 1):
            print(f"Transformando registro {i}/{len(dados['usuarios'])}")
            dados['valores'][i-1] = dados['valores'][i-1] * 1.1
        
        dados['transformado'] = True
        print("✅ Transformação concluída")
        return dados
    
    @task()
    @suppress_stdout
    def carregar(dados: dict):
        """Carrega dados transformados no destino"""
        print("Conectando ao banco de dados...")
        print("Criando tabela temporária...")
        print("Inserindo registros em lotes...")
        
        # Simular carga
        total = len(dados['usuarios'])
        lote_size = 100
        for i in range(0, total, lote_size):
            lote_fim = min(i + lote_size, total)
            print(f"Inserindo lote {i//lote_size + 1}: registros {i+1}-{lote_fim}")
        
        print("Commitando transação...")
        print(f"✅ {total} registros carregados com sucesso")
        
        return f"✅ ETL Concluído: {total} registros processados"
    
    # Pipeline ETL
    dados = extrair()
    dados_transformados = transformar(dados)
    resultado = carregar(dados_transformados)


# Instanciar a DAG
exemplo_etl()
