# 📊 Tabela: PCPARAMETRORF

> **Descrição (Oracle):** Tabela de dados para o RF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NOME | VARCHAR2(50) | Nome do componente em que o Delphi irá fazer a conexão com o banco de dados. | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(100) | Resumo da atuação que o campo faz. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Filial que esta em uso. | CHAVE PRIMÁRIA (PK) | — |
| VALOR | VARCHAR2(100) | Dados do componente. | OPERACIONAL | — |
| VALORES | VARCHAR2(2000) | Configurações de tela do módulo | OPERACIONAL | — |
| TIPO | VARCHAR2(20) | Tipo de variável do parâmetro | OPERACIONAL | — |
| MODULO | VARCHAR2(20) | Módulo do parâmetro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
