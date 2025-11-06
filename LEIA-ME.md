# 📚 Pacote de Otimização de Logs para Airflow

## 🎯 Objetivo

Reduzir **85-95% do volume de logs** no Apache Airflow através de um decorator simples e configurações otimizadas.

---

## 📦 Conteúdo

```
exemplos_uso_utils/
├── LEIA-ME.md                   📄 Este arquivo (índice)
├── INSTALACAO_RAPIDA.md         ⚡ Guia de instalação passo a passo
├── README_UTILS.md              📖 Documentação técnica completa
│
├── utils.py                     🔧 Decorator @suppress_stdout
│
├── exemplo_01_simples.py        📝 Exemplo básico (1 task)
├── exemplo_02_etl.py            📝 Pipeline ETL (3 tasks)
├── exemplo_03_comparacao.py     📝 Comparação COM/SEM supressão
└── exemplo_04_erros.py          📝 Tratamento de erros
```

---

## 🚀 Por Onde Começar?

### 1️⃣ Instalação Rápida
👉 **[INSTALACAO_RAPIDA.md](INSTALACAO_RAPIDA.md)**
- Guia prático em 5 passos
- Configuração do Docker Compose
- Configuração do airflow_local_settings.py
- Checklist de instalação

### 2️⃣ Documentação Técnica
👉 **[README_UTILS.md](README_UTILS.md)**
- Como funciona o decorator
- Exemplos de uso
- Boas práticas
- Troubleshooting
- Configurações avançadas

### 3️⃣ Exemplos Práticos
Copie para sua pasta `dags/` e teste:
- `exemplo_01_simples.py` - Uso básico
- `exemplo_02_etl.py` - Pipeline completo
- `exemplo_03_comparacao.py` - Comparação de logs
- `exemplo_04_erros.py` - Tratamento de erros

---

## ⚡ Resumo de Instalação

**3 passos básicos:**

1. **Copie** `utils.py` para `dags/meu_projeto/tasks/`
2. **Crie** arquivos `__init__.py` nas pastas
3. **Use** `@suppress_stdout` nas suas tasks

**2 passos opcionais (recomendados):**

4. **Configure** `config/airflow_local_settings.py`
5. **Ajuste** `docker-compose.yaml`

**Resultado:** Logs 85-95% menores! 📉

---

## 🆘 Problemas Comuns

**Erro de import?** → Verifique `__init__.py` nas pastas  
**Logs aparecem ainda?** → Adicione `@suppress_stdout`  
**Config não carrega?** → Configure `PYTHONPATH` no Docker

📖 **Detalhes:** Veja [INSTALACAO_RAPIDA.md](INSTALACAO_RAPIDA.md) ou [README_UTILS.md](README_UTILS.md)

---

**Versão:** 1.0  
**Compatível:** Apache Airflow 2.x | Python 3.9+
