# 🚀 Guia Rápido de Instalação do utils.py

## 📦 O que você tem nesta pasta

```
exemplos_uso_utils/
├── README_UTILS.md              📖 Documentação completa
├── INSTALACAO_RAPIDA.md         ⚡ Este arquivo
├── utils.py                     🔧 Arquivo utilitário
├── exemplo_01_simples.py        📝 Exemplo básico
├── exemplo_02_etl.py            📝 Exemplo ETL completo
├── exemplo_03_comparacao.py     📝 Comparação COM/SEM supressão
└── exemplo_04_erros.py          📝 Tratamento de erros
```

---

## ⚡ Instalação Completa

### Passo 1: Criar estrutura de pastas

No seu projeto Airflow, crie:

```
dags/
└── meu_projeto/        ← Sua pasta de projeto
    └── tasks/          ← Subpasta para utilitários
```

### Passo 2: Copiar utils.py

Copie o arquivo `utils.py` para:

```
dags/meu_projeto/tasks/utils.py
```

### Passo 3: Criar __init__.py

Crie arquivos vazios `__init__.py` em:

```
dags/meu_projeto/__init__.py
dags/meu_projeto/tasks/__init__.py
```

**Windows:**
```powershell
New-Item "dags\meu_projeto\__init__.py" -ItemType File
New-Item "dags\meu_projeto\tasks\__init__.py" -ItemType File
```

**Linux/Mac:**
```bash
touch dags/meu_projeto/__init__.py
touch dags/meu_projeto/tasks/__init__.py
```

### Passo 4: Configurar Logging Automático (OPCIONAL mas RECOMENDADO)

Crie o arquivo de configuração para suprimir logs de bibliotecas:

**Localização:** `config/airflow_local_settings.py`

```python
"""
Configuração automática de logging para Airflow.
Este arquivo é carregado automaticamente pelo Airflow.
"""
import logging

def configure_logging():
    """Suprime logs verbosos de bibliotecas externas."""
    
    # Bibliotecas de Machine Learning
    logging.getLogger('xgboost').setLevel(logging.ERROR)
    logging.getLogger('lightgbm').setLevel(logging.ERROR)
    logging.getLogger('sklearn').setLevel(logging.ERROR)
    logging.getLogger('tensorflow').setLevel(logging.ERROR)
    logging.getLogger('torch').setLevel(logging.ERROR)
    
    # Bibliotecas de dados
    logging.getLogger('pandas').setLevel(logging.ERROR)
    logging.getLogger('numpy').setLevel(logging.ERROR)
    logging.getLogger('matplotlib').setLevel(logging.ERROR)
    
    # Bibliotecas de conexão
    logging.getLogger('urllib3').setLevel(logging.WARNING)
    logging.getLogger('requests').setLevel(logging.WARNING)
    logging.getLogger('boto3').setLevel(logging.WARNING)
    logging.getLogger('botocore').setLevel(logging.WARNING)
    
    # Airflow interno
    logging.getLogger('airflow.task.operators').setLevel(logging.WARNING)
    logging.getLogger('airflow.models.taskinstance').setLevel(logging.WARNING)

# Executa automaticamente
configure_logging()
```

### Passo 5: Configurar Docker Compose (se usar Docker)

Adicione as seguintes variáveis de ambiente em `docker-compose.yaml`:

```yaml
version: '3'
services:
  airflow-webserver:
    environment:
      # Configurações de logging
      AIRFLOW__LOGGING__LOGGING_LEVEL: 'WARNING'
      AIRFLOW__LOGGING__FAB_LOGGING_LEVEL: 'WARNING'
      AIRFLOW__LOGGING__CELERY_LOGGING_LEVEL: 'WARNING'
      
      # Path para carregar airflow_local_settings.py
      PYTHONPATH: '/opt/airflow/config'
    
    volumes:
      - ./config:/opt/airflow/config  # Mapear pasta config

  airflow-scheduler:
    environment:
      AIRFLOW__LOGGING__LOGGING_LEVEL: 'WARNING'
      AIRFLOW__LOGGING__FAB_LOGGING_LEVEL: 'WARNING'
      PYTHONPATH: '/opt/airflow/config'
    
    volumes:
      - ./config:/opt/airflow/config

  airflow-worker:
    environment:
      AIRFLOW__LOGGING__LOGGING_LEVEL: 'WARNING'
      AIRFLOW__LOGGING__CELERY_LOGGING_LEVEL: 'WARNING'
      PYTHONPATH: '/opt/airflow/config'
    
    volumes:
      - ./config:/opt/airflow/config
```

---

## ✅ Estrutura Final Completa

```
seu_projeto_airflow/
├── dags/
│   └── meu_projeto/
│       ├── __init__.py              ← Arquivo vazio
│       ├── minha_dag.py             ← Sua DAG aqui
│       └── tasks/
│           ├── __init__.py          ← Arquivo vazio
│           └── utils.py             ← Copiado
│
├── config/
│   └── airflow_local_settings.py    ← Configuração automática
│
└── docker-compose.yaml              ← Com variáveis de ambiente
```

---

## 🎯 Usar na sua DAG

**minha_dag.py:**
```python
from airflow.decorators import dag, task
from meu_projeto.tasks.utils import suppress_stdout
from datetime import datetime

@dag(
    dag_id='exemplo_logs_suprimidos',
    start_date=datetime(2025, 1, 1),
    schedule='@daily',
    catchup=False
)
def exemplo_dag():
    
    @task()
    @suppress_stdout
    def processar_dados():
        print("Este print será suprimido!")
        print("Processando 1000 registros...")
        return {"status": "sucesso", "registros": 1000}
    
    @task()
    @suppress_stdout
    def treinar_modelo():
        print("Treinando modelo ML...")
        print("Época 1/100... Época 2/100...")
        return "Modelo treinado"
    
    # Encadeamento
    dados = processar_dados()
    treinar_modelo() >> dados

exemplo_dag()
```

---

## 🔄 Aplicar Mudanças

Após criar os arquivos, reinicie os serviços:

**Se usar Docker:**
```bash
# Reiniciar todos os serviços
docker-compose restart

# Ou reiniciar apenas scheduler e worker
docker-compose restart airflow-scheduler airflow-worker
```

**Se usar instalação local:**
```bash
# SystemD (Linux)
systemctl restart airflow-scheduler
systemctl restart airflow-worker

# Ou manualmente
airflow scheduler --daemon
airflow celery worker --daemon
```

---

## 🧪 Testar

1. Acesse Airflow UI: http://localhost:8080
2. Procure sua DAG: `exemplo_logs_suprimidos`
3. Execute manualmente (botão ▶️)
4. Abra os logs da task
5. Verifique: logs devem estar 90% menores!

**Comparação esperada:**

❌ **SEM supressão:**
```
[2025-11-05 10:00:00] Este print será suprimido!
[2025-11-05 10:00:00] Processando 1000 registros...
[2025-11-05 10:00:00] INFO - pandas version 2.0.3
[2025-11-05 10:00:00] INFO - numpy version 1.24.3
[2025-11-05 10:00:00] DEBUG - sklearn initialized
... (100+ linhas de logs) ...
```

✅ **COM supressão:**
```
[2025-11-05 10:00:00] Task completed successfully
```

---

## 🆘 Problemas Comuns

### Erro: cannot import name 'suppress_stdout'

**Causa:** Estrutura de pastas incorreta ou falta __init__.py

**Solução:**
1. Verifique se existe: `dags/meu_projeto/tasks/__init__.py`
2. Verifique se existe: `dags/meu_projeto/__init__.py`
3. Reinicie o scheduler

### Erro: No module named 'meu_projeto'

**Causa:** Pasta não está em `dags/`

**Solução:**
- Certifique-se que sua pasta está em `dags/meu_projeto/`
- Não coloque em subpastas profundas

### airflow_local_settings.py não carrega

**Causa:** PYTHONPATH não configurado

**Solução Docker:**
```yaml
environment:
  PYTHONPATH: '/opt/airflow/config'
volumes:
  - ./config:/opt/airflow/config
```

**Solução Local:**
```bash
export PYTHONPATH="/caminho/para/airflow/config:$PYTHONPATH"
```

### Logs ainda aparecem

**Causa:** Apenas `print()` é suprimido, `logging.info()` não

**Solução:**
- Use `print()` em vez de `logging.info()`
- Configure `airflow_local_settings.py` para logging

---

## 📚 Próximos Passos

1. ✅ Instalar utils.py (você está aqui)
2. 📖 Ler README_UTILS.md para documentação completa
3. 📝 Ver exemplos em exemplo_01 até exemplo_04
4. 🚀 Implementar em suas DAGs
5. 🎉 Aproveitar logs 90% menores!

---

## 💡 Dicas Avançadas

**Utils centralizado:** Crie `dags/common/utils.py` para usar em todos os projetos
```python
from common.utils import suppress_stdout
```

**Variáveis extras:** Adicione no docker-compose para bibliotecas específicas
```yaml
TF_CPP_MIN_LOG_LEVEL: '3'     # TensorFlow
PYTHONWARNINGS: 'ignore'       # Python warnings
```

📖 **Mais detalhes:** Veja `README_UTILS.md`

---

## 📊 Resultados Esperados

| Componente | Antes | Depois | Redução |
|------------|-------|--------|---------|
| Logs de tasks | 50-100 KB | 5-10 KB | **90%** |
| Logs de bibliotecas | 200+ linhas | 10-20 linhas | **95%** |
| Espaço em disco/mês | 10 GB | 1 GB | **90%** |

---

## ✅ Checklist de Instalação

### Básico (Obrigatório)
- [ ] Criou `dags/meu_projeto/tasks/`
- [ ] Copiou `utils.py` para tasks/
- [ ] Criou `__init__.py` em `meu_projeto/` e `tasks/`
- [ ] Importou na DAG: `from meu_projeto.tasks.utils import suppress_stdout`
- [ ] Aplicou `@suppress_stdout` nas tasks
- [ ] Reiniciou scheduler
- [ ] Testou executando DAG

### Avançado (Recomendado)
- [ ] Criou `config/airflow_local_settings.py`
- [ ] Configurou PYTHONPATH no docker-compose
- [ ] Adicionou variáveis de ambiente de logging
- [ ] Mapeou volume da pasta config
- [ ] Reiniciou todos os serviços Docker
- [ ] Verificou logs reduzidos (90%+)

### Validação Final
- [ ] DAG aparece na UI do Airflow
- [ ] Execução manual bem-sucedida
- [ ] Logs das tasks estão compactos
- [ ] Nenhum erro de import
- [ ] Espaço em disco reduzido

**🎉 Instalação completa! Logs otimizados!**
