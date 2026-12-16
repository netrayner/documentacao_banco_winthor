# 📊 Tabela: PCMETAPRODUTIVIDADE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMETAPRODUTIVIDADE | NUMBER(6,0) | Cod. Meta de produtividade | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Cód. Filial da meta cadastrada | OPERACIONAL | — |
| MES | VARCHAR2(2) | Mês de referencia da meta | OPERACIONAL | — |
| ANO | VARCHAR2(4) | Ano de referencia da meta | OPERACIONAL | — |
| DTCANCELAMENTO | DATE | Dt. De cancelamento da meta | OPERACIONAL | — |
| CODFUNCCANCELAMENTO | NUMBER(8,0) | Cód. Do funcionario que cancelou a meta | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
