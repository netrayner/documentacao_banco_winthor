# 📊 Tabela: PCLOGXMLIMPORTADO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Codigo da Filial | OPERACIONAL | — |
| CHAVEXMLIMPORTACAO | VARCHAR2(100) | Chave de importação do XML | OPERACIONAL | — |
| DATA | DATE | Data de cadastro | OPERACIONAL | — |
| ROTINACAD | VARCHAR2(40) | Rotina de Cadastro do XML | OPERACIONAL | — |
| CODFUNCCAD | NUMBER(8,0) | Código do funcionário cadastrou o XML | OPERACIONAL | — |
| DTCANCEL | DATE | Data de Cancelamento | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Transação de venda | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Transação de Entrada | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
