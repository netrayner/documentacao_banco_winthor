# 📊 Tabela: PCMEIOSPAGTO

> **Descrição (Oracle):** Tabela de Meios de Pagamento do ECF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial do meio de pagamento. | CHAVE PRIMÁRIA (PK) | — |
| NUMCAIXA | NUMBER(4,0) | Número do caixa. | CHAVE PRIMÁRIA (PK) | — |
| NUMCAIXAFISCAL | NUMBER(4,0) | Número do emissor de cupom fiscal. | CHAVE PRIMÁRIA (PK) | — |
| CODCOB | VARCHAR2(4) | Código de cobrança. | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Data da compra. | CHAVE PRIMÁRIA (PK) | — |
| TIPODOC | VARCHAR2(30) | Tipo de documento. | CHAVE PRIMÁRIA (PK) | — |
| VALOR | NUMBER(12,2) | Valor da forma de pagamento. | OPERACIONAL | — |
| EXPORTOU | VARCHAR2(1) | Exportado. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
