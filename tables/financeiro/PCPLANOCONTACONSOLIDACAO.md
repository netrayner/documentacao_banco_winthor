# 📊 Tabela: PCPLANOCONTACONSOLIDACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDPLACONCONSOL | NUMBER(8,0) | PK, código incrementado pela sequência DFSEQ_PCPLANOCONTACONSOL | CHAVE PRIMÁRIA (PK) | — |
| IDEMPCONSOL | NUMBER(8,0) | FK Código da empresa referência a tabela PCEMPCONSOLIDACAO | CHAVE ESTRANGEIRA (FK) | [PCEMPCONSOLIDACAO](../outros/PCEMPCONSOLIDACAO.md) |
| CODFILIAL | VARCHAR2(2) | Código da filial informada na rotina 2132 | OPERACIONAL | — |
| ANO | NUMBER(4,0) | Ano informado na rotina 2132 | OPERACIONAL | — |
| CNPJEMP | VARCHAR2(14) | CNPJ da empresa | OPERACIONAL | — |
| CODCONTA | VARCHAR2(20) | Código analítico da conta | OPERACIONAL | — |
| DESCCONTA | VARCHAR2(50) | Descrição da conta | OPERACIONAL | — |
| NATUREZACONTA | VARCHAR2(1) | natureza da conta (C/D) | OPERACIONAL | — |
| SALDO | NUMBER(12,2) | Saldo da conta | OPERACIONAL | — |
| NATUREZASALDO | VARCHAR2(1) | natureza do saldo (C/D) | OPERACIONAL | — |
| CODPLANOCONTA | NUMBER(5,0) | Código do plano de contas | CHAVE ESTRANGEIRA (FK) | [PCMODELOPC](../outros/PCMODELOPC.md) |
| CODREDUZIDO_PC | VARCHAR2(12) | Código reduzido da conta WinThor | CHAVE ESTRANGEIRA (FK) | [PCMODELOPC](../outros/PCMODELOPC.md) |

---
*Documentação gerada automaticamente.*
