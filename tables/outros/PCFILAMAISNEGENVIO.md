# 📊 Tabela: PCFILAMAISNEGENVIO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | VARCHAR2(240) | ID da tabela | CHAVE PRIMÁRIA (PK) | — |
| TRANSACAO | NUMBER(10,0) | Número do pedido da PCPEDC ou PCNFSAID | OPERACIONAL | — |
| FILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| TIPOTRANSACAO | VARCHAR2(20) | Pedido, Nota, Cancelamento de Nota | OPERACIONAL | — |
| DTHORAOPERACAO | TIMESTAMP(6) | Data e hora da operação | OPERACIONAL | — |
| OPERACAO | NUMBER(1,0) | Codigo da operação realizada | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
