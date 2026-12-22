# 📊 Tabela: PCESTPAF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Codigo do produto | CHAVE PRIMÁRIA (PK) | — |
| QTEST | NUMBER(22,8) | Quantidade produto estoque | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Codigo da filial | CHAVE PRIMÁRIA (PK) | — |
| MD5PAF | VARCHAR2(200) | Assinatura MD5 do registro do PAF | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
