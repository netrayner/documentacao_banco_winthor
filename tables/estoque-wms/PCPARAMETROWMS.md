# 📊 Tabela: PCPARAMETROWMS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NOME | VARCHAR2(50) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| VALOR | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(1000) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Indica o codigo da filial. | CHAVE PRIMÁRIA (PK) | — |
| TIPO | VARCHAR2(20) | Tipo de dado do parâmetro | OPERACIONAL | — |
| TITULO | VARCHAR2(80) | Título do parâmetro | OPERACIONAL | — |
| PROCESSO | VARCHAR2(20) | Processo logístico do parâmetro | OPERACIONAL | — |
| CODAGRUPAMENTO | NUMBER(2,0) | Agrupamento dos parâmetros | CHAVE ESTRANGEIRA (FK) | [PCPARAMETROWMSAGRUP](PCPARAMETROWMSAGRUP.md) |
| NUMSEQ | NUMBER(4,0) | Sequência de ordenação do parâmetro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
