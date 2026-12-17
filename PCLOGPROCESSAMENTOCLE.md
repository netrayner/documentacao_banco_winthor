# 📊 Tabela: PCLOGPROCESSAMENTOCLE

> **Descrição (Oracle):** Tabela de logs de processamento da capa de lote

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLE | NUMBER(10,0) | Código da Carta de Correção | CHAVE PRIMÁRIA (PK) | — |
| LOG | CLOB | Descrição do Log | OPERACIONAL | — |
| DTAHORAGERACAO | DATE | Data e hora da geração do log | OPERACIONAL | — |
| ORDEM | NUMBER(6,0) | Ordem do Processamento | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
