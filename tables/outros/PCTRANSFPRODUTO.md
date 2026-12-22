# 📊 Tabela: PCTRANSFPRODUTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSENT | NUMBER(10,0) | Número da transação de entrada | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação de saída | OPERACIONAL | — |
| CODPRODORIG | NUMBER(6,0) | Código do produto de origem | OPERACIONAL | — |
| CODPRODDEST | NUMBER(6,0) | Código do produto de destino | OPERACIONAL | — |
| DTTRANSF | DATE | data da transferencia do estoque | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Cód.Funcionario que realizou a transferencia | OPERACIONAL | — |
| QTESTPRODORIG | NUMBER(22,8) | Qt.Est.Produto Origem | OPERACIONAL | — |
| QTESTPRODDEST | NUMBER(22,8) | Qt.Est.Produto Destino | OPERACIONAL | — |
| QTTRANSF | NUMBER(22,8) | Qt.Transferida | OPERACIONAL | — |
| FATOR | NUMBER(6,2) | Fator de conversão para o produto destino | OPERACIONAL | — |
| OBS | VARCHAR2(500) | Observação da transferencia. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
