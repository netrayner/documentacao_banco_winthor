# 📊 Tabela: PCAPURACAOICMS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| LIVRO | VARCHAR2(4) | Tipo de livro selecionado para impressão. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial apuração. | CHAVE PRIMÁRIA (PK) | — |
| MES | NUMBER(2,0) | Mês de apuração. | CHAVE PRIMÁRIA (PK) | — |
| ANO | NUMBER(4,0) | Ano de apuração. | CHAVE PRIMÁRIA (PK) | — |
| NOMECAMPO | VARCHAR2(20) | Nome do campo setado. | CHAVE PRIMÁRIA (PK) | — |
| VALORCAMPO | VARCHAR2(200) | Valor do campo setado. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
