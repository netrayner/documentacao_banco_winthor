# 📊 Tabela: PCTRANSFVIRT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DTTRANSF | DATE | Data da transferência | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do Produto | OPERACIONAL | — |
| QT | NUMBER(18,6) | Quantidade | OPERACIONAL | — |
| NUMTRANSVENDATRANSF | NUMBER(10,0) | Nr. Transação da saída de transferência | OPERACIONAL | — |
| NUMTRANSENTTRANSF | NUMBER(10,0) | Nr. Transação da entrada de transferência | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Nr. carregamento | OPERACIONAL | — |
| CODFILIALVENDA | VARCHAR2(2) | Filial de venda | OPERACIONAL | — |
| CODFILIALNF | VARCHAR2(2) | Filial Virtual | OPERACIONAL | — |
| DTCANCEL | DATE | Data do cancelamento | OPERACIONAL | — |
| DTDEVOL | DATE | Campo necessário para validação de devoluções | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Persiste o número do pedido originário | OPERACIONAL | — |
| VOLTARESTOQUEFILIALVIRTUAL | VARCHAR2(1) | Guada o valor original do parâmetro que define se o estoque fica ou não na filial vitual | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
