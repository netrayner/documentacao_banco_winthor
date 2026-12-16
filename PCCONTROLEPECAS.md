# 📊 Tabela: PCCONTROLEPECAS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMBONUS | NUMBER(6,0) | Número do bônus de recebimento | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Codigo do produto recebido | OPERACIONAL | — |
| PESO | NUMBER(22,8) | Peso da Peça recebida | OPERACIONAL | — |
| ID_PECA | NUMBER(20,0) | Identificador único da peça | CHAVE PRIMÁRIA (PK) | — |
| NUMPED | NUMBER(10,0) | Número do pedido vinculo ao bonus | OPERACIONAL | — |
| EXCLUIDO | VARCHAR2(1) | informará se o produto excluido | OPERACIONAL | — |
| DATA_ENTRADA | DATE | Data da entrada da peca | OPERACIONAL | — |
| CODAUXILIAR | VARCHAR2(30) | codigo auxiliar do produto | OPERACIONAL | — |
| NUMINVENT | NUMBER(8,0) | Numero do inventario | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Numero da transacao de venda | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Numero transacao de entrada | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
