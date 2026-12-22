# 📊 Tabela: PCWMSCORTE

> **Descrição (Oracle):** Tabela de Corte WNS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data atual do Registro | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Filial de Corte | OPERACIONAL | — |
| NUMTRANSWMS | NUMBER(10,0) | Registro do WMS | OPERACIONAL | — |
| NUMCAR | NUMBER(10,0) | Carregamento do Pedido(s) | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Numero do Pedido | OPERACIONAL | — |
| NUMOS | NUMBER(12,0) | Numero da OS | OPERACIONAL | — |
| TIPOOS | NUMBER(3,0) | Tipo de OS definida na 528 | OPERACIONAL | — |
| NUMPALETE | NUMBER(6,0) | Palete que foi feito o corte | OPERACIONAL | — |
| CODENDERECO | NUMBER(10,0) | Endereço do Palete | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Codigo do Produto | OPERACIONAL | — |
| QTCORTADA | NUMBER(20,8) | Qt Cortada | OPERACIONAL | — |
| QT | NUMBER(20,8) | Qt do Pedido | OPERACIONAL | — |
| CODFUNCOS | NUMBER(8,0) | Funcionario Conferente | OPERACIONAL | — |
| CODFUNCCORTE | NUMBER(8,0) | Funcionario de Corte | OPERACIONAL | — |
| CODMOTIVO | NUMBER(6,0) | Motivo do Corte | OPERACIONAL | — |
| CODROTINA | NUMBER(8,0) | Rotina que efetivou | OPERACIONAL | — |
| CODOPER | CHAR(1) | Indica qual é a operação associada com o registro | OPERACIONAL | — |
| TIPOCORTE | CHAR(1) | Tipo Corte | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Número do lote cortado | OPERACIONAL | — |
| OBS | VARCHAR2(30) | Observacao do corte | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
