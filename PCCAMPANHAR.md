# 📊 Tabela: PCCAMPANHAR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCAMPANHA | NUMBER(10,0) | Indica o código da campanha. | CHAVE PRIMÁRIA (PK) | — |
| CODUSUR | NUMBER(4,0) | Indica o código do RCA da campanha. | CHAVE PRIMÁRIA (PK) | — |
| CODSUPERV | NUMBER(4,0) | Indica o código do Supervisor do RCA da campanha. | OPERACIONAL | — |
| METAQTDE | NUMBER(6,0) | Indica a meta em quantidade por RCA. | OPERACIONAL | — |
| METAVALOR | NUMBER(18,6) | Indica a meta em valor por RCA. | OPERACIONAL | — |
| METAQTPOSITIV | NUMBER(6,0) | Indica a meta em quantidade de clientes positivados por RCA. | OPERACIONAL | — |
| METAPERCPOSITIV | NUMBER(6,2) | Indica a meta em percentual de clientes positivados por RCA. | OPERACIONAL | — |
| QTMIXMINIMOPOSITIV | NUMBER(6,0) | Indica a quantidade do mix mínimo a ser vendido para considerar como positivação. | OPERACIONAL | — |
| QTCLIATIVOS | NUMBER(6,0) | Indica a quantidade de clientes ativos por RCA no fechamento da campanha. | OPERACIONAL | — |
| QTCLIPOSITIVADOS | NUMBER(6,0) | Indica a quantidade de clientes positivados por RCA no fechamento da campanha. | OPERACIONAL | — |
| QTVENDAPRODRCA | NUMBER(14,4) | Indica a quantidade total vendida de cada produto da campanha pelo RCA no fechamento da campanha. | OPERACIONAL | — |
| VLVENDAPRODRCA | NUMBER(18,6) | Indica o valor total vendido de cada produto da campanha pelo RCA no fechamento da campanha. | OPERACIONAL | — |
| VLPREMIACAO | NUMBER(18,6) | Indica o valor total da premiação paga ao RCA no fechamento da campanha. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
