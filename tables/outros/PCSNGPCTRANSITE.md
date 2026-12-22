# 📊 Tabela: PCSNGPCTRANSITE

> **Descrição (Oracle):** Itens das Transações para envio ao SNGPC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANS | NUMBER(12,0) | Número da Transação | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do Produto | CHAVE PRIMÁRIA (PK) | — |
| NUMLOTE | VARCHAR2(15) | Número do Lote | CHAVE PRIMÁRIA (PK) | — |
| QUANTIDADE | NUMBER(20,6) | Quantidade | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
