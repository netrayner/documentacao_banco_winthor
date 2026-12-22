# 📊 Tabela: PCPLPAGI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPLPAG | NUMBER(4,0) | Código do plano de pagamento | CHAVE PRIMÁRIA (PK) | — |
| CODLINHAPROD | NUMBER(6,0) | Código da linha de produto | CHAVE PRIMÁRIA (PK) | — |
| PERCBONIFIC | NUMBER(10,2) | % bonificação | OPERACIONAL | — |
| PERCDESCCOM | NUMBER(10,2) | % desconto comercial | OPERACIONAL | — |
| PERCDESCFIN | NUMBER(10,2) | % desconto financeiro | OPERACIONAL | — |
| PERCCOMISS | NUMBER(10,2) | % comissão | OPERACIONAL | — |
| PERMDESCQTDE | VARCHAR2(1) | Permite desconto por quantidade | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
