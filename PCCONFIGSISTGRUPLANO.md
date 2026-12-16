# 📊 Tabela: PCCONFIGSISTGRUPLANO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSISTEMA | VARCHAR2(20) | Código do Sistema | CHAVE PRIMÁRIA (PK) | — |
| CODGRUPO | NUMBER(6,0) | Código do Grupo | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(40) | Descrição do Grupo | OPERACIONAL | — |
| VALORAGRUPAMENTOETICO | VARCHAR2(4000) | Valores do Agrupamento de Planos Éticos | OPERACIONAL | — |
| VALORAGRUPAMENTOGENERICO | VARCHAR2(4000) | Valores de Agrupamento de Planos Genéricos | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
