# 📊 Tabela: PCLANCELIMINADO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDLANCELIMINADO | NUMBER(8,0) | PK, código incrementado pela sequência DFSEQ_PCLANCELIMINADO | OPERACIONAL | — |
| IDPLACONCONSOL | NUMBER(8,0) | FK Código do plano de contas referência a tabela PCPLANOCONTACONSOLIDACAO | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial informada na rotina 2132 | OPERACIONAL | — |
| ANO | NUMBER(4,0) | Ano informado na rotina 2132 | OPERACIONAL | — |
| CNPJEMP | VARCHAR2(14) | CNPJ da empresa | OPERACIONAL | — |
| CODCONTA | VARCHAR2(20) | Código analítico da conta | OPERACIONAL | — |
| VALOR | NUMBER(12,2) | Saldo da conta | OPERACIONAL | — |
| NATUREZA | VARCHAR2(1) | natureza do saldo (C/D) | OPERACIONAL | — |
| IDEMPCONSOL | NUMBER(8,0) | Código da empresa participante | CHAVE ESTRANGEIRA (FK) | [PCEMPCONSOLIDACAO](../outros/PCEMPCONSOLIDACAO.md) |
| CODPLANOCONTA | NUMBER(5,0) | Código do plano de contas | CHAVE ESTRANGEIRA (FK) | [PCMODELOPC](../outros/PCMODELOPC.md) |
| CODREDUZIDO_PC | VARCHAR2(12) | Código reduzido da conta | CHAVE ESTRANGEIRA (FK) | [PCMODELOPC](../outros/PCMODELOPC.md) |

---
*Documentação gerada automaticamente.*
