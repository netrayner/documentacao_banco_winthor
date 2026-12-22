# 📊 Tabela: PCLOGALTCLI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| MATRICULA | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| DTALTERACAO | DATE | Sem descrição | OPERACIONAL | — |
| ROTINA | VARCHAR2(40) | Rotina | OPERACIONAL | — |
| OBS | VARCHAR2(40) | Observação. | OPERACIONAL | — |
| CAMPO | VARCHAR2(30) | Nome campo que foi alterado. | OPERACIONAL | — |
| VALORANT | CLOB | Valor anterior do campo antes da alteração. | OPERACIONAL | — |
| VALORATU | CLOB | Valor atual do campo. | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Código do funcionario que realizou a alteração. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
