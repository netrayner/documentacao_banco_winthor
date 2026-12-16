# 📊 Tabela: PCCLIENTFILIALMED

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLI | NUMBER(6,0) | Código do Cliente | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | CHAVE PRIMÁRIA (PK) | — |
| CLIENTEFONTEST | VARCHAR2(1) | Calcula ST Fonte | OPERACIONAL | — |
| REPASSE | VARCHAR2(1) | Calcula Repasse | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Código da Cobrança | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Código do Plano Pagamento | OPERACIONAL | — |
| CODPLPAGETICO | NUMBER(4,0) | Código do Plano Pag. Ético | OPERACIONAL | — |
| CODPLPAGGENERICO | NUMBER(4,0) | Código do Plano Pag. Genérico | OPERACIONAL | — |
| CODUSUR1 | NUMBER(4,0) | RCA 1 | OPERACIONAL | — |
| CODFILIALRETIRA | VARCHAR2(2) | Código da Filial Retira | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Código do RCA padrão da venda | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
