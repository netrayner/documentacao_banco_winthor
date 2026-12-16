# 📊 Tabela: PCBLOQUEIOSPEDIDO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código sequencial | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Numero do pedido | OPERACIONAL | — |
| CODMOTIVO | NUMBER(6,0) | Codigo do motivo | OPERACIONAL | — |
| CODMOTBLOQUEIO | NUMBER(8,0) | Código motivo da rotina 307 | OPERACIONAL | — |
| MOTIVO | VARCHAR2(200) | Descrição do motivo | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | B =Bloqueado,L= Liberado | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | C =Comercial,F= Financeiro | OPERACIONAL | — |
| CODFUNCLIBERA | NUMBER(8,0) | Código do funcionário que efetuou a liberação do motivo de bloqueio | OPERACIONAL | — |
| DTLIBERA | DATE | Data da liberação deste motivo de bloqueio | OPERACIONAL | — |
| DTINCLUSAO | DATE | Indica a data e hora que foi inserido o bloqueio para o pedido | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
