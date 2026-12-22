# 📊 Tabela: PCCENTROCUSTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DESCRICAO | VARCHAR2(40) | Descrição do Centro de Custo. | OPERACIONAL | — |
| CODCENTROCUSTO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| RECEBE_LANCTO | VARCHAR2(1) | Indica se o Nível do Centro de custos recebe lançamentos | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | Indica se o Nível do Centro de custos está ativo. | OPERACIONAL | — |
| CODIGOCENTROCUSTO | VARCHAR2(40) | Código do centro de custo | CHAVE PRIMÁRIA (PK) | — |
| CODIGOCENTROCUSTOINTFOLHA | VARCHAR2(40) | Cód. Centro de Custo - RM | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de Inclusão | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de Alteração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
