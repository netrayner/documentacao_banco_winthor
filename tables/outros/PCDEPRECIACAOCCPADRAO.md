# 📊 Tabela: PCDEPRECIACAOCCPADRAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGOCENTROCUSTO | VARCHAR2(40) | Código do Centro de Custos | CHAVE PRIMÁRIA (PK) | — |
| CODPLANOCONTA | NUMBER(5,0) | Código do Plano de Contas | CHAVE PRIMÁRIA (PK) | — |
| CODREDUZIDO_PC | VARCHAR2(12) | Código Reduzido da Conta Contábil | CHAVE PRIMÁRIA (PK) | — |
| TIPODEPRECIACAO | VARCHAR2(1) | B-VALOR BEM C-VALOR CORRIGIDO A-VALOR ATRIBUIDO | CHAVE PRIMÁRIA (PK) | — |
| PERCENTUAL | NUMBER(10,6) | Percentual de Rateio | OPERACIONAL | — |
| CODGRUPO | NUMBER(6,0) | Código do Grupo | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
