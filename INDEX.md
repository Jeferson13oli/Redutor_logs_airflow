# 📑 Índice - Otimização de Logs para Airflow

## 🎯 O que é este pacote?

Ferramentas para **reduzir 85-95% dos logs** no Apache Airflow.

---

## 📖 Documentação

| Arquivo | Descrição | Quando usar |
|---------|-----------|-------------|
| **[LEIA-ME.md](LEIA-ME.md)** | Visão geral e resumo | Primeiro arquivo a ler |
| **[INSTALACAO_RAPIDA.md](INSTALACAO_RAPIDA.md)** | Guia de instalação (5 passos) | Para configurar tudo |
| **[README_UTILS.md](README_UTILS.md)** | Documentação técnica completa | Para entender detalhes |

---

## 🔧 Arquivos Técnicos

| Arquivo | Descrição |
|---------|-----------|
| **utils.py** | Decorator `@suppress_stdout` |

---

## 📝 Exemplos Práticos

| Arquivo | Descrição | Complexidade |
|---------|-----------|--------------|
| **exemplo_01_simples.py** | Task única básica | ⭐ Fácil |
| **exemplo_02_etl.py** | Pipeline ETL (3 tasks) | ⭐⭐ Médio |
| **exemplo_03_comparacao.py** | COM vs SEM supressão | ⭐⭐ Médio |
| **exemplo_04_erros.py** | Tratamento de erros | ⭐⭐⭐ Avançado |

---

## 🚀 Início Rápido

```bash
# 1. Leia a visão geral
cat LEIA-ME.md

# 2. Siga o guia de instalação
cat INSTALACAO_RAPIDA.md

# 3. Copie utils.py para seu projeto
cp utils.py ../dags/meu_projeto/tasks/

# 4. Teste um exemplo
cp exemplo_01_simples.py ../dags/
```

---

## 📊 Resultados

- ✅ **85-95%** de redução de logs
- ✅ **10 GB → 1 GB** de espaço em disco/mês
- ✅ **100+ linhas → 5-10 linhas** por task

---

## ✅ Ordem Recomendada

1. 📄 **LEIA-ME.md** - Entenda o que é
2. ⚡ **INSTALACAO_RAPIDA.md** - Configure tudo
3. 📖 **README_UTILS.md** - Aprenda os detalhes
4. 📝 **exemplo_01_simples.py** - Teste o básico
5. 📝 **exemplo_02_etl.py** - Veja um caso real

---

**Versão:** 1.0 | **Airflow:** 2.x | **Python:** 3.9+
