# 📊 Tabela: PCNFEPDVSUPER

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| SEQDOCTO | NUMBER(10,0) | Número sequencial do documento PDV Super. | CHAVE PRIMÁRIA (PK) | — |
| NROEMPRESA | NUMBER(3,0) | Número da empresa PDV Super | CHAVE PRIMÁRIA (PK) | — |
| NROCHECKOUT | NUMBER(3,0) | Número do checkout | CHAVE PRIMÁRIA (PK) | — |
| NUMPED | NUMBER(10,0) | Chave do pedido Winthor. | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número identificador da transação | OPERACIONAL | — |
| POSICAO | VARCHAR2(1) | Se o pedido foi finalizado com sucesso ou não E - Erro / F - Finalizado | OPERACIONAL | — |
| DETALHE | CLOB | Arquivo json referente o status da NFE | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
