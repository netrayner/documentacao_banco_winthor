# 📊 Tabela: PCCOMPVENDAPENDLOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQVENDA | NUMBER(20,0) | Número Sequencia Venda | OPERACIONAL | — |
| NUMSEQ | NUMBER(6,0) | Número Sequencia Pedido Compra | CHAVE PRIMÁRIA (PK) | — |
| QTDE | NUMBER(20,6) | Quantidade Pedido de Compra | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número Pedido de Compra | CHAVE PRIMÁRIA (PK) | — |
| NUMPEDVENDA | NUMBER(10,0) | Número Pedido de Venda | OPERACIONAL | — |
| NUMPEDPAI | NUMBER(10,0) | Número do Pedido de Compra Máster | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número da Transação de Entrada | CHAVE PRIMÁRIA (PK) | — |
| LIBERADOVENDA | VARCHAR2(1) | Informa de está liberado para venda ou não | OPERACIONAL | — |
| NUMSEQENT | NUMBER(6,0) | Número Sequencia Entrada | CHAVE PRIMÁRIA (PK) | — |
| DTMOV | DATE | Data da movimentação | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Matricula do funcionário que fez a exclusão | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(48) | Nome da rotina que fez o cadastro | OPERACIONAL | — |
| VERSAO | VARCHAR2(20) | Versão da rotina que fez o cadastro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
