# 📊 Tabela: PCDESCONTORESTRICAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Indica o código da campanha de desconto. | CHAVE PRIMÁRIA (PK) | — |
| TIPO | NUMBER(2,0) | Indica o tipo da restrição de desconto: 1-FILIAL, 2-REGIÃO, 3-RAMO, 4-SUPERVISOR, 5-RCA, 6-CLIENTE, 7-DISTRIBUIÇÃO. | CHAVE PRIMÁRIA (PK) | — |
| CODIGOA | VARCHAR2(4) | Indica o código alfanumérico de restrição. | CHAVE PRIMÁRIA (PK) | — |
| CODIGON | NUMBER(10,0) | Indica o código numérico de restrição. | CHAVE PRIMÁRIA (PK) | — |
| SYNCFV | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
