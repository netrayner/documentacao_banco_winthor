# 📊 Tabela: PCFORNECCOTACAOIMP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFORNECCOTIMP | NUMBER(8,0) | Sequencial da tabela | CHAVE PRIMÁRIA (PK) | — |
| NUMCOTACAO | NUMBER(8,0) | Número da cotação | CHAVE ESTRANGEIRA (FK) | [PCCOTACAOIMP](PCCOTACAOIMP.md) |
| CODFORNEC | NUMBER(8,0) | Código do fornecedor | OPERACIONAL | — |
| FORNECEDOR | VARCHAR2(60) | Nome do fornecedor | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(4000) | Observação | OPERACIONAL | — |
| INCOTERM | VARCHAR2(5) | Código INCOTERM - Frete | OPERACIONAL | — |
| CODMOEDA | NUMBER(6,0) | Código da moeda | OPERACIONAL | — |
| PERCADIANTAMENTO | NUMBER(22,8) | Percentual de pagamento tipo adiantamento | OPERACIONAL | — |
| PERCAVISTA | NUMBER(22,8) | Percentual de pagamento tipo à vista | OPERACIONAL | — |
| PERCAPRAZO | NUMBER(22,8) | Percentual de pagamento tipo a prazo | OPERACIONAL | — |
| VLCOTACAO | NUMBER(18,6) | Valor da cotação da moeda no dia da cotação do produto | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
