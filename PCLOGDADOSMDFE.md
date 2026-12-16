# 📊 Tabela: PCLOGDADOSMDFE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data do log | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Código do funcionário | OPERACIONAL | — |
| CODROTINA | NUMBER(6,0) | Código da rotina | OPERACIONAL | — |
| COLUNA | VARCHAR2(30) | Nome da coluna | OPERACIONAL | — |
| TIPOVALOR | VARCHAR2(1) | Tipo do valor da coluna (N: numerico; A: alfanumerido; D: data) | OPERACIONAL | — |
| VALORNOVO | VARCHAR2(2000) | Novo valor da coluna | OPERACIONAL | — |
| VALORANTERIOR | VARCHAR2(2000) | Valor anterior da coluna | OPERACIONAL | — |
| OBSERVACOES | VARCHAR2(100) | Observações sobre a alteração | OPERACIONAL | — |
| MAQUINA | VARCHAR2(64) | Maquina onde foi realizada a alteração | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(64) | Programa utilizado para realizar a alteração | OPERACIONAL | — |
| TERMINAL | VARCHAR2(30) | Terminal utilizado para realizar a alteração | OPERACIONAL | — |
| OSUSER | VARCHAR2(30) | Usuário do Sistema Operacional | OPERACIONAL | — |
| OBSERVACOES2 | VARCHAR2(2000) | Observações sobre a alteração | OPERACIONAL | — |
| OBSERVACOES3 | VARCHAR2(100) | Observações sobre a alteração | OPERACIONAL | — |
| NUMTRANSACAO | NUMBER(10,0) | Número da transação do MDFe | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
