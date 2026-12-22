# 📊 Tabela: PCFILAMAISNEGRETORNO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | VARCHAR2(240) | ID da tabela | OPERACIONAL | — |
| TRANSACAO | NUMBER(10,0) | Número do pedido da PCPEDC ou PCNFSAID | OPERACIONAL | — |
| FILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| OPERACAO | NUMBER(1,0) | Inclusão, Alteração ou Cancelamento | OPERACIONAL | — |
| DTHORAOPERACAO | TIMESTAMP(6) | Data e hora da operação | OPERACIONAL | — |
| TIPOTRANSACAO | VARCHAR2(20) | Tipo transação que ocorrerá retorno | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
