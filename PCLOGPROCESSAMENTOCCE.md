# 📊 Tabela: PCLOGPROCESSAMENTOCCE

> **Descrição (Oracle):** Tabela de logs de processamento da carta de correção

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCCE | NUMBER(10,0) | Código da Carta de Correção | CHAVE PRIMÁRIA (PK) | — |
| LOG | CLOB | Descrição do Log | OPERACIONAL | — |
| DTAHORAGERACAO | DATE | Data e hora da geração do log | OPERACIONAL | — |
| ORDEM | NUMBER(6,0) | Ordem do Processamento | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
