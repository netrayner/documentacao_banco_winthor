# 📊 Tabela: PCFLUPESQRAPIDASELECT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSELECT | VARCHAR2(25) | Código do selector | CHAVE PRIMÁRIA (PK) | — |
| CODPESQUISARAPIDA | VARCHAR2(25) | Código da pesquisa rápida | CHAVE ESTRANGEIRA (FK) | [PCFLUPESQRAPIDA](PCFLUPESQRAPIDA.md) |
| LABEL | VARCHAR2(130) | Classificador do selector | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
