# 📊 Tabela: PCFLUPESQRAPIDAFILTRO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILTRO | VARCHAR2(25) | Código do filtro | CHAVE PRIMÁRIA (PK) | — |
| CODPESQUISARAPIDA | VARCHAR2(25) | Código da pesquisa rápida | CHAVE ESTRANGEIRA (FK) | [PCFLUPESQRAPIDA](PCFLUPESQRAPIDA.md) |
| LABEL | VARCHAR2(130) | Classificador do filtro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
