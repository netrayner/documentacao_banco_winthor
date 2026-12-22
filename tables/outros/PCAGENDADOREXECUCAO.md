# 📊 Tabela: PCAGENDADOREXECUCAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODAGENDADORMALHAEXECUCAO | NUMBER(10,0) | Identificador da tabela | CHAVE PRIMÁRIA (PK) | — |
| CODAGENDADORMALHA | NUMBER(10,0) | Código da malha a ser executada | CHAVE ESTRANGEIRA (FK) | [PCAGENDADORMALHA](PCAGENDADORMALHA.md) |
| CODFILIAL | VARCHAR2(10) | Código da filial | OPERACIONAL | — |
| TIMEZONE | NUMBER(10,0) | Timezone da execução | OPERACIONAL | — |
| DATAPROXIMAEXECUCAO | TIMESTAMP(6) | Data e hora da próxima execução | OPERACIONAL | — |
| DATAINICIO | TIMESTAMP(6) | Data de início da execução | OPERACIONAL | — |
| DATAFIM | TIMESTAMP(6) | Data e hora final da execução | OPERACIONAL | — |
| SITUACAOEXECUCAO | VARCHAR2(1) | Situação da execução | OPERACIONAL | — |
| LOG | CLOB | Log da execução | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
