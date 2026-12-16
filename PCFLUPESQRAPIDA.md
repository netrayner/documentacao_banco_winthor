# 📊 Tabela: PCFLUPESQRAPIDA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPESQUISA | VARCHAR2(25) | Código da pesquisa | CHAVE PRIMÁRIA (PK) | — |
| ID_EXTERNO | VARCHAR2(25) | Id do Identity | OPERACIONAL | — |
| NOME_EXIBICAO_PT_BR | VARCHAR2(130) | Nome para exibição em português | OPERACIONAL | — |
| NOME_EXIBICAO_EN_US | VARCHAR2(130) | Nome para exibição em inglês | OPERACIONAL | — |
| NOME_PT_BR | VARCHAR2(130) | Nome em português | OPERACIONAL | — |
| NOME_EN_US | VARCHAR2(130) | Nome em inglês | OPERACIONAL | — |
| DESCRICAO_PT_BR | VARCHAR2(255) | Descrição em português | OPERACIONAL | — |
| DESCRICAO_EN_US | VARCHAR2(255) | Descrição em inglês | OPERACIONAL | — |
| URL | VARCHAR2(255) | URL base do serviço | OPERACIONAL | — |
| URLMODEL | VARCHAR2(255) | URL do modelo | OPERACIONAL | — |
| URLDATA | VARCHAR2(255) | URL dos dados | OPERACIONAL | — |
| URLAUTOCOMPLETE | VARCHAR2(255) | URL para dados de autocomplete | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
