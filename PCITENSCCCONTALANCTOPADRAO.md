# 📊 Tabela: PCITENSCCCONTALANCTOPADRAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODLANCPADRAO | NUMBER(10,0) | Código do Lançamento Padrão | CHAVE PRIMÁRIA (PK) | — |
| NATUREZA | VARCHAR2(1) | Natureza do Lançamento | CHAVE PRIMÁRIA (PK) | — |
| CODREDUZIDO_PC | NUMBER(10,0) | Código Reduzido da Conta Contábil | CHAVE PRIMÁRIA (PK) | — |
| CODIGOCENTROCUSTO | VARCHAR2(40) | Código do Centro de Custos | CHAVE PRIMÁRIA (PK) | — |
| PERCENTUAL | NUMBER(10,6) | Percentual de Rateio | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
