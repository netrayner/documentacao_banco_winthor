# 📊 Tabela: PCESTOQUEDEPOSITOPROD

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da Filial | CHAVE PRIMÁRIA (PK) | — |
| CODDEPOSITO | NUMBER(10,0) | Código do Depósito | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do Produto | CHAVE PRIMÁRIA (PK) | — |
| QTESTOQUE | NUMBER(22,8) | Qtde. Estoque | OPERACIONAL | — |
| QTRESERVADA | NUMBER(22,8) | Qtde. Estoque Reservado | OPERACIONAL | — |
| QTPENDENTE | NUMBER(22,8) | Qtde. Estoque Pendente | OPERACIONAL | — |
| QTBLOQUEADA | NUMBER(22,8) | Qtde. Estoque Bloqueado | OPERACIONAL | — |
| QTINDENIZADA | NUMBER(22,8) | Qtde. Estoque Avariado | OPERACIONAL | — |
| DTLANC | DATE | Dt. Lançamento/Alteração | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Cod. Func. Lançamento/Alteração | OPERACIONAL | — |
| QTMINIMA | NUMBER(22,8) | Qtde. minima para o item do depósito. | OPERACIONAL | — |
| QTMAXIMA | NUMBER(22,8) | Qtde. maxima para o item do depósito. | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Cód. Barras do item do depósito. | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Nr. do lote do item do depósito. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
