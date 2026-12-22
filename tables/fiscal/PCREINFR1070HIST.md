# 📊 Tabela: PCREINFR1070HIST

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(8,0) | Identificador | CHAVE PRIMÁRIA (PK) | — |
| R1070_ID | NUMBER(8,0) | Identificador do registro R1070 | OPERACIONAL | — |
| INIVALID | VARCHAR2(7) | Inicio da validade | OPERACIONAL | — |
| FIMVALID | VARCHAR2(7) | Final da validade | OPERACIONAL | — |
| HASHCADASTRO | CHAR(32) | Código HASH do cadastro | OPERACIONAL | — |
| HASHVALIDADE | CHAR(32) | Código HASH de validade | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data de exclusão | OPERACIONAL | — |
| DTTRANSMISSAO | DATE | Data de transmissão | OPERACIONAL | — |
| TIPOTRANSMISSAO | VARCHAR2(50) | Tipo de transmissão | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Codigo do funcionario da ultima alteração | OPERACIONAL | — |
| DTULTALTER | DATE | Data da ultima alteração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
