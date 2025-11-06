"""
Exemplo 1: DAG Simples com @suppress_stdout
===============================================
Este exemplo mostra o uso básico do decorator para uma task única.

IMPORTANTE: Ajuste o import abaixo conforme sua estrutura de pastas!
"""

from datetime import datetime, timedelta
from airflow.decorators import dag, task

# ===== AJUSTE ESTE IMPORT CONFORME SUA ESTRUTURA =====
# Opção 1: Projeto específico
from meu_projeto.tasks.utils import suppress_stdout

# Opção 2: Pasta centralizada
# from common.utils import suppress_stdout
# ======================================================

default_args = {
    'owner': 'airflow',
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}


@dag(
    dag_id='exemplo_01_simples',
    default_args=default_args,
    description='Exemplo simples de uso do @suppress_stdout',
    schedule=None,  # Manual
    start_date=datetime(2025, 1, 1),
    catchup=False,
    tags=['exemplo', 'utils'],
)
def exemplo_simples():
    """
    DAG com uma única task que processa dados.
    Prints internos não aparecem nos logs.
    """
    
    @task()
    @suppress_stdout
    def processar_dados():
        """Processa dados com logs suprimidos"""
        # Estes prints NÃO aparecerão nos logs
        print("=" * 50)
        print("Iniciando processamento de dados...")
        print("=" * 50)
        
        # Simular processamento
        dados = []
        for i in range(1, 101):
            print(f"Processando item {i}/100")
            dados.append(i * 2)
        
        print(f"\n✅ Processamento concluído!")
        print(f"Total de itens processados: {len(dados)}")
        print("=" * 50)
        
        # Apenas o return aparece no log
        return f"✅ Processados {len(dados)} itens com sucesso"
    
    # Executar task
    processar_dados()


# Instanciar a DAG
exemplo_simples()
