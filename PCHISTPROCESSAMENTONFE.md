# 📊 Tabela: PCHISTPROCESSAMENTONFE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSACAO | NUMBER(10,0) | Número da transação | CHAVE PRIMÁRIA (PK) | — |
| MOVIMENTO | VARCHAR2(1) | Tipo da movimentação(Entrada ou Saida) | CHAVE PRIMÁRIA (PK) | — |
| ORDEM | NUMBER(10,0) | Ordem da log | CHAVE PRIMÁRIA (PK) | — |
| LOG | VARCHAR2(1000) | Mesagem do log | OPERACIONAL | — |
| DTAHORAGERACAO | DATE | Data de inclusão no log | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
