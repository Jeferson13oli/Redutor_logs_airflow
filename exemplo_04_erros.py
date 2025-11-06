"""
Exemplo 4: Tratamento de Erros com @suppress_stdout
=====================================================
Demonstra como o decorator restaura stdout em caso de erro.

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
    'retries': 0,  # Sem retry para demonstração
    'retry_delay': timedelta(minutes=5),
}


@dag(
    dag_id='exemplo_04_erros',
    default_args=default_args,
    description='Demonstração de tratamento de erros com supressão de logs',
    schedule=None,  # Manual
    start_date=datetime(2025, 1, 1),
    catchup=False,
    tags=['exemplo', 'erro', 'debug'],
)
def exemplo_erros():
    """
    DAG que demonstra comportamento em caso de erro.
    """
    
    @task()
    @suppress_stdout
    def task_com_sucesso():
        """Task que executa com sucesso"""
        print("Processando dados...")
        print("Etapa 1: OK")
        print("Etapa 2: OK")
        print("Etapa 3: OK")
        print("✅ Tudo certo!")
        return "✅ Task executada com sucesso"
    
    @task()
    @suppress_stdout
    def task_com_erro():
        """Task que gera erro - stdout será restaurado"""
        print("Iniciando processamento...")
        print("Etapa 1: OK")
        print("Etapa 2: OK")
        print("Etapa 3: Simulando erro...")
        
        # Simular erro
        raise ValueError("❌ Erro simulado: Falha no processamento!")
        
        # Este código não será executado
        print("Etapa 4: OK")
        return "Concluído"
    
    @task()
    @suppress_stdout
    def task_com_try_except():
        """Task que trata erro internamente"""
        print("Iniciando processamento com tratamento de erro...")
        
        try:
            print("Tentando operação arriscada...")
            # Simular operação que pode falhar
            resultado = 10 / 0  # Vai gerar ZeroDivisionError
            print(f"Resultado: {resultado}")
            
        except ZeroDivisionError as e:
            print(f"⚠️ Erro capturado: {e}")
            print("Aplicando lógica alternativa...")
            resultado = 0
        
        print("✅ Processamento concluído com tratamento de erro")
        return f"✅ Task concluída (resultado: {resultado})"
    
    # Executar tasks
    task_com_sucesso() >> task_com_try_except()
    # task_com_erro()  # Descomente para testar erro


# Instanciar a DAG
exemplo_erros()


"""
COMPORTAMENTO ESPERADO:

1. task_com_sucesso():
   - Prints NÃO aparecem
   - Log mostra apenas: "✅ Task executada com sucesso"

2. task_com_erro() (se descomentar):
   - Prints anteriores NÃO aparecem
   - Stack trace completo é exibido:
     Traceback (most recent call last):
       ...
     ValueError: ❌ Erro simulado: Falha no processamento!

3. task_com_try_except():
   - Prints NÃO aparecem (erro tratado internamente)
   - Log mostra apenas: "✅ Task concluída (resultado: 0)"

RESUMO:
- ✅ Sucesso: Logs suprimidos
- ❌ Erro: Stack trace completo exibido
- ⚠️ Erro tratado: Logs suprimidos
"""
