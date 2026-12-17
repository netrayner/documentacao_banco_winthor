# 📊 Tabela: PCAPURACAOICMSDIEF

> **Descrição (Oracle):** Tabela de apuração do Livro de ICMS DIEF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial apuração da DIEF. | CHAVE PRIMÁRIA (PK) | — |
| MES | NUMBER(2,0) | Mês de apuração da DIEF. | CHAVE PRIMÁRIA (PK) | — |
| ANO | NUMBER(4,0) | Ano de apuração da DIEF. | CHAVE PRIMÁRIA (PK) | — |
| NOMECAMPO | VARCHAR2(20) | Nome do campo no formulário. | CHAVE PRIMÁRIA (PK) | — |
| VALORCAMPO | VARCHAR2(80) | Valor do campo formulário. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
