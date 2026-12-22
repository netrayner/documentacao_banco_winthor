# 📊 Tabela: PCRENDIMENTOSPEDIRBNI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSERVICO | NUMBER(8,0) | Código do serviço | CHAVE PRIMÁRIA (PK) | — |
| CODTIPORENDIMENTO | NUMBER(10,0) | Código natureza do rendimento | CHAVE ESTRANGEIRA (FK) | [PCTIPORENDIMENTOSBNI](../outros/PCTIPORENDIMENTOSBNI.md) |
| VALORBRUTONF | NUMBER(14,2) | Valor bruto da nota\t | OPERACIONAL | — |
| VALORBASERENTENCAO | NUMBER(14,2) | Valor da base de retenção | OPERACIONAL | — |
| PERCRETENCAO | NUMBER(14,2) | Valor do percentual de retenção | OPERACIONAL | — |
| VALORRETENCAOIR | NUMBER(14,2) | Valor de retenção | OPERACIONAL | — |
| OBSERVACOES | VARCHAR2(200) | Observações | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
