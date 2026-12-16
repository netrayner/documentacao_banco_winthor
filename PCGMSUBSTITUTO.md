# 📊 Tabela: PCGMSUBSTITUTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código de identificação, sequencial de cadastro | CHAVE PRIMÁRIA (PK) | — |
| MATRICULA | NUMBER(8,0) | Matricula do funcionário substituto utilizada na PCEMPR | OPERACIONAL | — |
| NOME | VARCHAR2(40) | Nome do funcionário substituto | OPERACIONAL | — |
| SITUACAO | VARCHAR2(1) | Situação ativa "A" ou inativa "I" | OPERACIONAL | — |
| DATACADASTRO | DATE | Data do cadastro | OPERACIONAL | — |
| DATAEXCLUSAO | DATE | Data da exclusão do cadastro | OPERACIONAL | — |
| DATAINICIAL | DATE | Data inicio de substituição | OPERACIONAL | — |
| DATAFINAL | DATE | Data fim da substituição | OPERACIONAL | — |
| COD_CADRCA | NUMBER(4,0) | Código de rca do substituido | OPERACIONAL | — |
| SUBSTITUIDO | VARCHAR2(40) | Nome do substituido | OPERACIONAL | — |
| MATRICULA_SUBSTITUIDO | NUMBER(8,0) | Matricula do substituido | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
