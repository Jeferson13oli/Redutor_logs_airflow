"""
Exemplo 3: Task COM e SEM @suppress_stdout (Comparação)
=========================================================
Demonstra a diferença entre usar e não usar o decorator.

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
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}


@dag(
    dag_id='exemplo_03_comparacao',
    default_args=default_args,
    description='Comparação: COM vs SEM supressão de logs',
    schedule=None,  # Manual
    start_date=datetime(2025, 1, 1),
    catchup=False,
    tags=['exemplo', 'comparacao'],
)
def exemplo_comparacao():
    """
    Execute esta DAG para ver a diferença de logs.
    """
    
    @task()
    def sem_supress_stdout():
        """Task SEM supressão - Logs aparecem"""
        print("=" * 60)
        print("TASK SEM @suppress_stdout")
        print("=" * 60)
        print("Iniciando processamento...")
        
        for i in range(1, 21):
            print(f"[SEM SUPRESSÃO] Processando item {i}/20")
        
        print("✅ Processamento concluído")
        print("=" * 60)
        return "Task SEM supressão concluída - LOGS COMPLETOS ACIMA ⬆️"
    
    @task()
    @suppress_stdout
    def com_suppress_stdout():
        """Task COM supressão - Logs NÃO aparecem"""
        print("=" * 60)
        print("TASK COM @suppress_stdout")
        print("=" * 60)
        print("Iniciando processamento...")
        
        for i in range(1, 21):
            print(f"[COM SUPRESSÃO] Processando item {i}/20")
        
        print("✅ Processamento concluído")
        print("=" * 60)
        return "Task COM supressão concluída - LOGS SUPRIMIDOS ✅"
    
    # Executar ambas em sequência
    sem_supress_stdout() >> com_suppress_stdout()


# Instanciar a DAG
exemplo_comparacao()


"""
RESULTADO ESPERADO NOS LOGS:

Task 1 (sem_suppress_stdout):
============================================================
TASK SEM @suppress_stdout
============================================================
Iniciando processamento...
[SEM SUPRESSÃO] Processando item 1/20
[SEM SUPRESSÃO] Processando item 2/20
... (18 linhas intermediárias)
[SEM SUPRESSÃO] Processando item 20/20
✅ Processamento concluído
============================================================

Task 2 (com_suppress_stdout):
(apenas o return)
Task COM supressão concluída - LOGS SUPRIMIDOS ✅

REDUÇÃO DE LOGS: ~95% menos texto!
"""
