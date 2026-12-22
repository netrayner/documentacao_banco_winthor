# 📊 Tabela: PCCLIENTESEFAZ

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data da consulta realizada | OPERACIONAL | — |
| CODCLI | NUMBER(10,0) | Código do cliente | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido | OPERACIONAL | — |
| CODRETORNO | NUMBER(10,0) | Código de retorno do Sefaz | OPERACIONAL | — |
| ATIVONOSEFAZ | CHAR(1) | Estava ativo ou não no ato da consulta | OPERACIONAL | — |
| MOTIVO | VARCHAR2(1000) | Motivo do bloqueio do cliente no Sefaz | OPERACIONAL | — |
| CODUSUARIO | NUMBER(10,0) | Código do usuário que validou o cliente no Sefaz | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(40) | Nome do programa que realizou a consulta | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
