# 📊 Tabela: PCCENTRORECEITA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGOCENTRORECEITA | VARCHAR2(40) | Código do centro de receita. | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(40) | Descrição do centro de receita. | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | Indica se o nível do centro de receita está ativo. | OPERACIONAL | — |
| RECEBE_LANCTO | VARCHAR2(1) | Indica se o nível do centro de receita recebe lançamentos. | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de inclusão (somente data). | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração (somente data). | OPERACIONAL | — |
| CLASSIFICACAOCENTRORECEITA | VARCHAR2(1) | Indica a classificação do centro de receita do parâmetro 4154 da rotina 132 no momento. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
