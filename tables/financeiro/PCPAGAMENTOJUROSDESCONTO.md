# 📊 Tabela: PCPAGAMENTOJUROSDESCONTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| RECNUM | NUMBER(8,0) | Número do lançamento | CHAVE PRIMÁRIA (PK) | — |
| NUMNOTA | NUMBER(10,0) | Número da nota | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| DUPLIC | VARCHAR2(2) | Existe duplicata | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Ligação com PCPREST.PREST | OPERACIONAL | — |
| CODFORNEC | NUMBER(9,0) | Código do fornecedor | OPERACIONAL | — |
| VPAGO | NUMBER(14,2) | Valor pago | OPERACIONAL | — |
| VALORJUROS | NUMBER(14,2) | Valor dos juros | OPERACIONAL | — |
| VALORDESC | NUMBER(14,2) | Valor do desconto | OPERACIONAL | — |
| DTPAG | DATE | Data do pagamento | OPERACIONAL | — |
| RECNUMPRINC | NUMBER(8,0) | Número do lançamento principal | OPERACIONAL | — |
| GERADONF | VARCHAR2(1) | Gerou nota fiscal | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
