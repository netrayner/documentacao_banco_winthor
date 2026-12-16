# 📊 Tabela: PCLFREGE113

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODREG | NUMBER(10,0) | Código do registro. | CHAVE PRIMÁRIA (PK) | — |
| CODREGAJUSTE | NUMBER(10,0) | Código do registro de ajuste. | OPERACIONAL | — |
| CODPARTICIPANTE | NUMBER(6,0) | Código do participante. | OPERACIONAL | — |
| MODELO | VARCHAR2(2) | Modelo. | OPERACIONAL | — |
| SERIE | VARCHAR2(3) | Série. | OPERACIONAL | — |
| SUBSERIE | VARCHAR2(3) | Sub-Série. | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da nota fiscal. | OPERACIONAL | — |
| DTDOC | DATE | Data do documento. | OPERACIONAL | — |
| CODPROD | NUMBER(9,0) | Código do produto. | OPERACIONAL | — |
| VALORAJUSTE | NUMBER(16,2) | Valor do ajuste. | OPERACIONAL | — |
| CODINTERNO | VARCHAR2(20) | Código interno do produto | OPERACIONAL | — |
| CHAVENFE | VARCHAR2(45) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
