# 📊 Tabela: PCLOGCALCULOFRETE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATAREGISTRO | DATE | Data em que foi executada a alteração | OPERACIONAL | — |
| CODUSUARIO | NUMBER(8,0) | Código do usuário responsável pela alteração | OPERACIONAL | — |
| NUMCAR | NUMBER(10,0) | Número do carregamento | OPERACIONAL | — |
| CODCALCULO | NUMBER(10,0) | Código do cálculo de frete | OPERACIONAL | — |
| COLUNAALTERADA | VARCHAR2(30) | Coluna que foi alterada | OPERACIONAL | — |
| VALORANTERIOR | VARCHAR2(10) | Valor antes da alteração | OPERACIONAL | — |
| VALORATUAL | VARCHAR2(10) | Valor após a alteração | OPERACIONAL | — |
| MOTIVO | VARCHAR2(200) | Motivo da alteração | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(6) | Rotina responsável pelo registro | OPERACIONAL | — |
| APLICACAO | VARCHAR2(40) | Aplicação utilizada para fazer o registro | OPERACIONAL | — |
| TERMINAL | VARCHAR2(40) | Terminal utilizado pra o fazer o registro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
