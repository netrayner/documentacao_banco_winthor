# 📊 Tabela: PCEVENTOSPEDIDO

> **Descrição (Oracle):** Tabela descontos/acréscimos/prazos médios do plano de pagamento variável

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODEVENTO | NUMBER(8,0) | Código do evento | CHAVE PRIMÁRIA (PK) | — |
| CDMOTIVO | NUMBER(8,0) | Código do motivo | CHAVE PRIMÁRIA (PK) | — |
| CODUSURLANC | NUMBER(8,0) | Código do funcionário efetuou o lançamento | CHAVE PRIMÁRIA (PK) | — |
| DTLANC | DATE | Data de lançamento | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número de transação de venda | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do Pedido | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
