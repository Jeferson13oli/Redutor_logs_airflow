"""
Utilitários para DAGs do Airflow
Funções auxiliares para reduzir verbosidade e otimizar logs
"""
import sys
from io import StringIO
from functools import wraps


def suppress_stdout(func):
    """
    Decorator para suprimir prints (stdout) durante execução de tasks.
    Em caso de erro, restaura stdout para permitir debug.
    
    Uso:
        @task()
        @suppress_stdout
        def minha_task():
            print("Isso não aparecerá nos logs")
            # código da task
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        
        try:
            result = func(*args, **kwargs)
            return result
        except Exception as e:
            # Em caso de erro, restaurar stdout
            sys.stdout = old_stdout
            raise
        finally:
            # Sempre restaurar stdout ao final
            sys.stdout = old_stdout
    
    return wrapper
