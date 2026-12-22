# 📊 Tabela: PCDMPLFATOAGLUTINACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMFATOAGLUTINACAO | NUMBER(20,0) | Sequencial Combinação Fato Contábil x Aglutinação | CHAVE PRIMÁRIA (PK) | — |
| CODDMPL | NUMBER(10,0) | Código DMPL | CHAVE ESTRANGEIRA (FK) | [PCDMPL](PCDMPL.md) |
| CODFATOCONTABIL | VARCHAR2(20) | Código Fato Contábil | OPERACIONAL | — |
| CODAGLUTINACAO | VARCHAR2(100) | Código Aglutinação | OPERACIONAL | — |
| CODPLANOCONTA | NUMBER(5,0) | Código Plano de Contas | CHAVE ESTRANGEIRA (FK) | [PCPLANOCONTA](../financeiro/PCPLANOCONTA.md) |
| ORDEMLINHA | NUMBER(5,0) | Ordem Linnha | OPERACIONAL | — |
| ORDEMCOLUNA | NUMBER(5,0) | Ordem Coluna | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
