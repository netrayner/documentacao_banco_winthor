# 📊 Tabela: PCCAIXABALCAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMSEQ | NUMBER(12,0) | Número sequencial dos registros, chave da tabela. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial. | OPERACIONAL | — |
| DTFECHA | DATE | Data do fechamento. | OPERACIONAL | — |
| DTINICIAL | DATE | Data inicial do período. | OPERACIONAL | — |
| DTFINAL | DATE | Data final do período. | OPERACIONAL | — |
| CODFUNCCHECKOUT | NUMBER(8,0) | Código do funcionário do checkout (se houver). | OPERACIONAL | — |
| NUMCHECKOUT | NUMBER(8,0) | Número do checkout (se houver). | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Código do funcionário que efetuou o fechamento. | OPERACIONAL | — |
| CODROTINA | NUMBER(6,0) | Código da rotina. | OPERACIONAL | — |
| CODCOBBANCO | VARCHAR2(4) | Código do caixa (tesouraria). | OPERACIONAL | — |
| FAIXANUMTRANS | VARCHAR2(2000) | Faixa de números de transação da tesouraria do fechamento. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
