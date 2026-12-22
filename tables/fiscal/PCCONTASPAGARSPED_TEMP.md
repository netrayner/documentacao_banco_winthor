# 📊 Tabela: PCCONTASPAGARSPED_TEMP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSVENDA | NUMBER(10,0) | Número de transação | OPERACIONAL | — |
| VALOR | NUMBER(20,6) | Valor em real | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Tipo do Registro | OPERACIONAL | — |
| VLDESCONTO | NUMBER(20,6) | Valor do Desconto | OPERACIONAL | — |
| VLJUROS | NUMBER(20,6) | Valor dos Juros | OPERACIONAL | — |
| VLDESPESAS | NUMBER(20,6) | Valor Despesas | OPERACIONAL | — |
| VLMULTA | NUMBER(20,6) | Valor da Multa | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da nota | OPERACIONAL | — |
| DOCBAIXA | VARCHAR2(20) | Documento de baixa que gerou o pagamento (NUMTRANSVENDA-PREST) | OPERACIONAL | — |
| VALORNOTA | NUMBER(20,6) | Valor total da nota | OPERACIONAL | — |
| VALORPARCELA | NUMBER(20,6) | Valor total da parcela | OPERACIONAL | — |
| RASTREAVEL | VARCHAR2(1) | Identifica se a nota é rastreavel ou não | OPERACIONAL | — |
| DTPAG | DATE | Data de pagamento do documento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
