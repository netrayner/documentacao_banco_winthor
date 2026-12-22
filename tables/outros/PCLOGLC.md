# 📊 Tabela: PCLOGLC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLI | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| CODEMITE | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| BLOQUEIO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| BLOQUEIOANT | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| LIMCRED | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| LIMCREDANT | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| DTREGLIMANT | DATE | Sem descrição | OPERACIONAL | — |
| DTVENCLIMCRED | DATE | Sem descrição | OPERACIONAL | — |
| DTVENCLIMANT | DATE | Sem descrição | OPERACIONAL | — |
| OBS | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| OBSANT | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| PRAZO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZOANT | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| CODCOBANT | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| OBS1 | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |
| OBS2 | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |
| OBS3 | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |
| OBS4 | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODPLPAGANT | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| LIMCREDCPF | NUMBER(14,2) | Indica o limite de crédito por CNPJ/CPF atual. | OPERACIONAL | — |
| LIMCREDCPFANT | NUMBER(14,2) | Indica o limite de crédito por CNPJ/CPF anterior. | OPERACIONAL | — |
| BLOQDEFINITIVO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| BLOQDEFINITIVOANT | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| UTILIZAPLPAGMEDICAMENTO | VARCHAR2(1) | Utiliza plano de pagamento  do medicamento | OPERACIONAL | — |
| UTILIZAPLPAGMEDICAMENTOANT | VARCHAR2(1) | Utiliza plano de pagamento  do medicamento anterior | OPERACIONAL | — |
| CODPLPAGETICO | NUMBER(4,0) | Código do plano de pagamento ético | OPERACIONAL | — |
| CODPLPAGETICOANT | NUMBER(4,0) | Código do plano de pagamento ético anterior | OPERACIONAL | — |
| CODPLPAGGENERICO | NUMBER(4,0) | Código do plano de pagamento genérico | OPERACIONAL | — |
| CODPLPAGGENERICOANT | NUMBER(4,0) | Código do plano de pagamento genérico anterior | OPERACIONAL | — |
| DTULTCOMP | DATE | Data da Última Compra | OPERACIONAL | — |
| DTULTCOMPANT | DATE | Data Anterior da Última Compra | OPERACIONAL | — |
| OBSALT | VARCHAR2(1000) | Observações da Alteração | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação de venda | OPERACIONAL | — |
| DUPLIC | NUMBER(10,0) | Duplicata | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Prestação | OPERACIONAL | — |
| NUMTRANSVENDAORIG | NUMBER(10,0) | Número da transação de venda original | OPERACIONAL | — |
| PRESTORIG | VARCHAR2(2) | Prestação original | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
