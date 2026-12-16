# 📊 Tabela: PCFLUPESQRAPIDARELAY

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODRELAY | VARCHAR2(25) | Código do relay | CHAVE PRIMÁRIA (PK) | — |
| CODPESQUISARAPIDA | VARCHAR2(25) | Código da pesquisa rápida | CHAVE ESTRANGEIRA (FK) | [PCFLUPESQRAPIDA](PCFLUPESQRAPIDA.md) |
| LABEL | VARCHAR2(130) | Classificador do relay | OPERACIONAL | — |
| RELAYSTATE | VARCHAR2(255) | Parametros de relay | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
