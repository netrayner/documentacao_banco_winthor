# 📊 Tabela: PCVENDAGIFTCARD

> **Descrição (Oracle):** Tabela de venda de Cartão Presente(Gift Card)

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPEDECF | NUMBER(10,0) | Numero do pedido | OPERACIONAL | — |
| NUMCAIXA | NUMBER(4,0) | Número do Caixa | OPERACIONAL | — |
| NUMSERIEEQUIP | VARCHAR2(30) | Número de série do equipamento | OPERACIONAL | — |
| DATA | DATE | Data da venda | CHAVE PRIMÁRIA (PK) | — |
| CODFUNCCX | NUMBER(8,0) | Codigo do funcionário que vendeu | OPERACIONAL | — |
| NUMCOO | NUMBER(8,0) | Número de COO do comprovante | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do Cliente | OPERACIONAL | — |
| VALOR | NUMBER(16,3) | Valor da venda | OPERACIONAL | — |
| NUMGIFTCARD | NUMBER(25,0) | Número do cartão Gift Card | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número de transação de Venda | OPERACIONAL | — |
| EXPORTADO | VARCHAR2(1) | Status da exportação | OPERACIONAL | — |
| DTEXPORTACAO | DATE | Data da exportação | OPERACIONAL | — |
| ASSINATURA | VARCHAR2(255) | Hash do arquivo de venda | OPERACIONAL | — |
| NUMFECHAMENTOMOVCX | NUMBER(10,0) | Numero de fechamento | OPERACIONAL | — |
| DTMOVIMENTOCX | DATE | Data de fechamento | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Código do RCA da venda | OPERACIONAL | — |
| NUMPEDHUB | VARCHAR2(50) | Identificador do pedido Web | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
