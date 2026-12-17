# 📊 Tabela: PCCERTIFIC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCERTIFIC | NUMBER(8,0) | Código do certificado | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| SERIE | VARCHAR2(1) | Série | OPERACIONAL | — |
| TIPODOC | VARCHAR2(1) | Tipo doc | OPERACIONAL | — |
| MARCA | VARCHAR2(40) | Marca | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Tipo | OPERACIONAL | — |
| CLASSE | VARCHAR2(40) | Classe | OPERACIONAL | — |
| ESTADO | VARCHAR2(2) | Estado | OPERACIONAL | — |
| PERCUMIDADE | NUMBER(6,3) | % umidade | OPERACIONAL | — |
| PERCMATEST | NUMBER(6,3) | % mat. estranha | OPERACIONAL | — |
| PERCQUEBRADO | NUMBER(6,3) | % quebrado | OPERACIONAL | — |
| PRODUTO | VARCHAR2(40) | Produto | OPERACIONAL | — |
| GRUPO | VARCHAR2(40) | Grupo | OPERACIONAL | — |
| SUBGRUPO | VARCHAR2(40) | Subgrupo | OPERACIONAL | — |
| DTINICIO | DATE | Data de inicio | OPERACIONAL | — |
| DTVENC | DATE | Data de vencimento | OPERACIONAL | — |
| PESOLIQ | NUMBER(16,4) | Peso liquido | OPERACIONAL | — |
| PESOUTILIZADO | NUMBER(16,4) | Peso utilizado | OPERACIONAL | — |
| ESTEMITSELO | VARCHAR2(80) | Estado emitente do selo | OPERACIONAL | — |
| ESTEMITCLASSIFIC | VARCHAR2(80) | Estado emitente da mensagem | OPERACIONAL | — |
| MENSAGEMNF | VARCHAR2(80) | Mensagem nf | OPERACIONAL | — |
| NUMCERTIFICADO | VARCHAR2(20) | Numero do certificado | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Indica o número do lote do certificado. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
