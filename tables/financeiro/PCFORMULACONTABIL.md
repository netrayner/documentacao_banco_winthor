# 📊 Tabela: PCFORMULACONTABIL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGOFORMULA | NUMBER(10,0) | Código do índice contabil | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(60) | Descrição do índice contabil | OPERACIONAL | — |
| CODPLANOCONTA | NUMBER(5,0) | Códido do plano de contas | OPERACIONAL | — |
| FORMULA | VARCHAR2(2000) | Formula definida para o índice | OPERACIONAL | — |
| CODTIPOINDICE | NUMBER(10,0) | Sem descrição | CHAVE ESTRANGEIRA (FK) | [PCTIPOINDICECONTABIL](PCTIPOINDICECONTABIL.md) |
| CODFAIXACONTABIL | NUMBER(10,0) | Código da faixa contabil | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
