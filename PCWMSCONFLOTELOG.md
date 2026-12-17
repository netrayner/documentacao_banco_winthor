# 📊 Tabela: PCWMSCONFLOTELOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMOS | NUMBER(10,0) | Número da OS | OPERACIONAL | — |
| CODENDERECO | NUMBER(8,0) | Codigo do Endereço | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código Do produto | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| DATA | DATE | Data de inserção | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Número do Lote | OPERACIONAL | — |
| QT | NUMBER(20,8) | Quantidade | OPERACIONAL | — |
| CODFUNCGER | NUMBER(8,0) | Código do funcionário | OPERACIONAL | — |
| STATUS | VARCHAR2(2) | Status ("A", "M") Automático e Manual | OPERACIONAL | — |
| MAQUINA | VARCHAR2(64) | Máquina do Usuário | OPERACIONAL | — |
| TIPOOS | NUMBER(2,0) | Tipo de OS | OPERACIONAL | — |
| DTVAL | DATE | Data de validade do lote ou endereço | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
