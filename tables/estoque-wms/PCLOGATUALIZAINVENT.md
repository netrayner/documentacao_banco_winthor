# 📊 Tabela: PCLOGATUALIZAINVENT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial do inventário | OPERACIONAL | — |
| DATA | DATE | Data de atualização do inventário | OPERACIONAL | — |
| NUMINVENT | NUMBER(8,0) | Número do inventário atualizado | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto do inventário | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Número do lote do produto | OPERACIONAL | — |
| QTINVENT | NUMBER(22,8) | Quantidade atualizada | OPERACIONAL | — |
| QTESTGER | NUMBER(22,8) | Estoque atual | OPERACIONAL | — |
| PERCDIF | NUMBER(22,8) | Percentual de diferença entre o estoque e a contagem | OPERACIONAL | — |
| CUSTOUTILIZADO | VARCHAR2(50) | O custo utilizado no inventário | OPERACIONAL | — |
| VLCUSTO | NUMBER(22,8) | Valor do custo utilizado | OPERACIONAL | — |
| QTDIF | NUMBER(22,8) | Quantidade de diferença | OPERACIONAL | — |
| VLDIF | NUMBER(22,8) | Valor da diferança | OPERACIONAL | — |
| TIPOAJUSTE | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
