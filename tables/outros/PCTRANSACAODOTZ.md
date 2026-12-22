# 📊 Tabela: PCTRANSACAODOTZ

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPEDECF | NUMBER(10,0) | Número do pedido no ECF | OPERACIONAL | — |
| NUMCAIXA | NUMBER(4,0) | Número do caixa | OPERACIONAL | — |
| NUMSERIEEQUIP | VARCHAR2(30) | Número de série do equipamento | OPERACIONAL | — |
| VERSAOROTINA | VARCHAR2(15) | Versão da rotina | OPERACIONAL | — |
| DATA | DATE | Data e hora | OPERACIONAL | — |
| CODFUNCCX | NUMBER(8,0) | Código do funcionário do caixa | OPERACIONAL | — |
| CPF | VARCHAR2(14) | CPF do cliente | OPERACIONAL | — |
| VALOR | NUMBER(22,6) | Valor da transação | OPERACIONAL | — |
| QTPONTOS | NUMBER(22,6) | Quantidade de pontos utilizado | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(300) | Observação geral | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
