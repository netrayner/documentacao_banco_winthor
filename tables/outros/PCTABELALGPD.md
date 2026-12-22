# 📊 Tabela: PCTABELALGPD

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODTABELA | NUMBER(8,0) | Identificador único | CHAVE PRIMÁRIA (PK) | — |
| CODPERSONA | NUMBER(8,0) | Código do persona | CHAVE ESTRANGEIRA (FK) | [PCPERSONALGPD](PCPERSONALGPD.md) |
| TABELA | VARCHAR2(40) | Tabela elegivél ao LGPD | OPERACIONAL | — |
| CAMPOIDBUSCA | VARCHAR2(40) | Campo que será utilizado para filtrar o registro da tabela | OPERACIONAL | — |
| CAMPOCHAVE | VARCHAR2(40) | Campo que é chave primaria da tabela | OPERACIONAL | — |
| HASH | VARCHAR2(32) | Hash para garantir a fidelidade do dados | OPERACIONAL | — |
| MATRICULA | NUMBER(8,0) | Código da matrícula do usuário que gravou o registro | OPERACIONAL | — |
| DATAHORA | DATE | Data e hora da gravação do registro | OPERACIONAL | — |
| CODTABELAPAI | NUMBER(8,0) | Código da tabela que relaciona a tabela pai | OPERACIONAL | — |
| CAMPOCHAVEPAI | VARCHAR2(40) | Campo chave que relaciona a tabela pai | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Indica se o registro está A - Ativo ou I - Inativo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
