# 📊 Tabela: PCINTEGRACAOWMSSAASITEM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMDOCWMSSAAS | NUMBER(14,0) | Número do documento integrado no WMS Saas | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| QTORIG | NUMBER(20,6) | Quantidade original do documento | OPERACIONAL | — |
| QT | NUMBER(20,6) | Quantidade do documento | OPERACIONAL | — |
| QTSEPARADA | NUMBER(20,6) | Quantidade separada do item | OPERACIONAL | — |
| QTCORTADA | NUMBER(20,6) | Quantidade cortada do item | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Número do lote | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Número de sequencia do item | OPERACIONAL | — |
| DTVALIDADE | DATE | Data de validade | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
