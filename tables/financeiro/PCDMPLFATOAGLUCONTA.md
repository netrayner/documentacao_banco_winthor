# 📊 Tabela: PCDMPLFATOAGLUCONTA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMFATOAGLUTINACAO | NUMBER(20,0) | Sequencial Combinação Fato Contábil x Aglutinação | CHAVE PRIMÁRIA (PK) | [PCDMPLFATOAGLUTINACAO](../outros/PCDMPLFATOAGLUTINACAO.md) |
| CODREDUZIDO_PC | VARCHAR2(12) | Código Conta | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(100) | Descrição | OPERACIONAL | — |
| NATUREZALANC | VARCHAR2(1) | Natureza Lançamento | OPERACIONAL | — |
| VALOR | NUMBER(18,2) | Valor do lançamento | OPERACIONAL | — |
| MES | NUMBER(2,0) | Mês onde ocorreu o lançamento. | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
