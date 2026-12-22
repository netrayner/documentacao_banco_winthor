# 📊 Tabela: PCMANIFESTOELETRONICOPEDAGIO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CNPJFORNECPEDAGIO | VARCHAR2(18) | CNPJ Forn. Pedágio | OPERACIONAL | — |
| CNPJRESPPAGPEDAGIO | VARCHAR2(18) | CNPJ/CFP Resp. pagamento do pedágio | OPERACIONAL | — |
| NUMCOMPRA | VARCHAR2(20) | Número de Compra | OPERACIONAL | — |
| VLPEDAGIO | NUMBER(15,2) | Valor do Pedágio | OPERACIONAL | — |
| NUMTRANSACAO | NUMBER(10,0) | Transação do MDFe | OPERACIONAL | — |
| TIPOVALEPEDAGIO | VARCHAR2(2) | Tipo do Vale Pedágio (01=TAG, 02=Cupom, 03=Cartão) | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
