# 📊 Tabela: PCCFO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFISCAL | NUMBER(8,0) | Código | CHAVE PRIMÁRIA (PK) | — |
| DESCCFO | VARCHAR2(60) | Descrição | OPERACIONAL | — |
| CODOPER | VARCHAR2(2) | Operação | OPERACIONAL | — |
| DESCSINTEGRA | VARCHAR2(200) | Sem descrição | OPERACIONAL | — |
| CODFISCALMASTER | NUMBER(8,0) | Código fiscal master | OPERACIONAL | — |
| OBSCFO | VARCHAR2(100) | Observação da NF | OPERACIONAL | — |
| CFOPINVERSO | NUMBER(8,0) | CFOP Inverso — Esse campo serve para devolução referente a venda. | OPERACIONAL | — |
| ESTOQUEEMTRANSITO | VARCHAR2(1) | Participa do processo de estoque em trÃ¢nsito. | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | DATA ALTERACAO | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
