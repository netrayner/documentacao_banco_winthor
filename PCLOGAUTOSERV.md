# 📊 Tabela: PCLOGAUTOSERV

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Código do Funcionário | OPERACIONAL | — |
| DATALOG | DATE | Data de criação do Log | OPERACIONAL | — |
| COLUNA | VARCHAR2(100) | Coluna Alterada | OPERACIONAL | — |
| VALORALTERADO | VARCHAR2(100) | Valor da Coluna alterado | OPERACIONAL | — |
| VALORANTERIOR | VARCHAR2(100) | Valor anterior da Coluna | OPERACIONAL | — |
| CHAVE | VARCHAR2(25) | Chave do registro | OPERACIONAL | — |
| CODROTINA | VARCHAR2(40) | Nome da Rotina | OPERACIONAL | — |
| VERSAO | VARCHAR2(12) | Versão da Rotina | OPERACIONAL | — |
| NOMETABELA | VARCHAR2(40) | Nome da tabela | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
