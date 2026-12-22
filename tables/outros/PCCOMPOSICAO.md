# 📊 Tabela: PCCOMPOSICAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPRODMASTER | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| METODO | VARCHAR2(4) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| QT | NUMBER(14,6) | Sem descrição | OPERACIONAL | — |
| NUMSEQ | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PERCPERDA | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| DTCADASTRO | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCCADASTRO | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DTULTALTER | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCALTER | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| LOTEPRODUCAOMASTER | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| FRACAOUMIDA | VARCHAR2(5) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| FRACAOSEPARACAO | NUMBER(20,8) | Sem descrição | OPERACIONAL | — |
| VALIDADE | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| UNESTRUTURA | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| ACEITAREQACIMAPREV | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMETAPA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMDECIMAIS | NUMBER(1,0) | Indica número de casas decimais usado na Ordem de Produção (rotinas 1615, 1616). \|Campo do tipo numérico, de tamanho 1, sem casas decimais. | OPERACIONAL | — |
| NUMDECIMAL | NUMBER(1,0) | Indica número de casas decimais usado na Ordem de Produção (rotinas 1615, 1616). | OPERACIONAL | — |
| PERCFORMULACAOTOTAL | NUMBER(6,3) | Indica o percentual da formulação. | OPERACIONAL | — |
| REPROCESSO | VARCHAR2(1) | Informa se a op é de reprocesso ou não. | OPERACIONAL | — |
| OBSMETODOTEMPS | VARCHAR2(200) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
