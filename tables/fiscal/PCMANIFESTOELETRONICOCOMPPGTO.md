# 📊 Tabela: PCMANIFESTOELETRONICOCOMPPGTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMEVENTO | NUMBER(10,0) | Número sequencial do evento | OPERACIONAL | — |
| TPCOMPONENTE | VARCHAR2(2) | Tipo do Componente | OPERACIONAL | — |
| VLCOMPONENTE | NUMBER(13,2) | Valor do Componente | OPERACIONAL | — |
| DESCRICAOCOMPONENTE | VARCHAR2(60) | Descrição do componente do tipo Outros | OPERACIONAL | — |
| VLCONTRATO | NUMBER(13,2) | Valor total do contrato | OPERACIONAL | — |
| INDPAG | NUMBER(1,0) | Indicador da Forma de Pagamento | OPERACIONAL | — |
| NUMSEQCOMP | NUMBER(10,0) | Número sequencial do componente | OPERACIONAL | — |
| NUMTRANSACAO | NUMBER(10,0) | Transação do MDF-e | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
