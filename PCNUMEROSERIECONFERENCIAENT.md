# 📊 Tabela: PCNUMEROSERIECONFERENCIAENT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDLINHAPCMOV | VARCHAR2(50) | ROWID da PCMOV | CHAVE PRIMÁRIA (PK) | — |
| NUMSERIE | VARCHAR2(60) | Número de série | CHAVE PRIMÁRIA (PK) | — |
| AVARIADO | VARCHAR2(1) | Informa se o número de série esta avariado | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Numero sequencial do item do recebimento | OPERACIONAL | — |
| CODMOTIVO | NUMBER(4,0) | Código do motivo de avaria da série | OPERACIONAL | — |
| DTVALIDADE | DATE | Data de validade informada | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
