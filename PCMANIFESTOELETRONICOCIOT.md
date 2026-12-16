# 📊 Tabela: PCMANIFESTOELETRONICOCIOT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSACAO | NUMBER(10,0) | Numero da Transacao do MDFe | OPERACIONAL | — |
| NUMMDFE | NUMBER(10,0) | Numero do MDFe | OPERACIONAL | — |
| NUMSEQ | NUMBER(3,0) | Sequencia de Lançamentos | OPERACIONAL | — |
| CPFCNPJ | VARCHAR2(14) | CNPJ CPF do responsavel pela geracao CIOT | OPERACIONAL | — |
| NUMCIOT | VARCHAR2(12) | Codigo do CIOT | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
