# 📊 Tabela: PCLOGHISTEST

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Campos para identificação da filial no Log\|\|Campo do tipo caracter, de tamanho 2 | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Campos para identificação do produto no Log\|\|Campo do tipo numérico, de tamanho 8, sem casas decimais | OPERACIONAL | — |
| QTESTANT | NUMBER(22,8) | Campos para identificação da quantidade de estoque anterior\|\|Campo do tipo numérico, de tamanho 22, com 8 casas decimais | OPERACIONAL | — |
| QTESTATUAL | NUMBER(22,8) | Campos para identificação da quantidade de estoque atual\|\|Campo do tipo numérico, de tamanho 22, com 8 casas decimais | OPERACIONAL | — |
| CUSTOCONTANT | NUMBER(18,8) | Campos para identificação do custo contábil anterior\|\|Campo do tipo numérico, de tamanho 18, com 6 casas decimais | OPERACIONAL | — |
| CUSTOCONTATUAL | NUMBER(18,8) | Campos para identificação do custo contábil atual\|\|Campo do tipo numérico, de tamanho 18, com 6 casas decimais | OPERACIONAL | — |
| DTALTER | DATE | Campos para identificação da data em que foi alterado o estoque\|\|Campo do tipo data | OPERACIONAL | — |
| ALTERPCEST | VARCHAR2(2) | Campos para identificar se o usuário permitiu que alterasse também o Estoque (PCEST).\|\|Campo do tipo caracter, de tamanho 2 | OPERACIONAL | — |
| CODFUNCALTER | NUMBER(8,0) | Campos para identificação do usuário que alterou o estoque. | OPERACIONAL | — |
| DATA | DATE | Indica a data historica do estoque. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
