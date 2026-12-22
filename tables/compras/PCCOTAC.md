# 📊 Tabela: PCCOTAC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPESQUISA | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DATAGERACAO | DATE | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| EMBALAGEM | VARCHAR2(12) | Sem descrição | OPERACIONAL | — |
| CODFUNCGERA | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DESCRICAOPESQ | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| TIPO | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(16,0) | Código auxiliar da embalagem a ser cotada | CHAVE PRIMÁRIA (PK) | — |
| SITUACAO | VARCHAR2(2) | Este campo é para dizer qual a situação da cotação que está sendo feita, se é Em edição e concluída. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
