# 📊 Tabela: PCALCADASAPROVPAGI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial do item da alçada diaria | CHAVE PRIMÁRIA (PK) | — |
| CODALCADA | NUMBER(10,0) | Código identificador da alçada a qual pertence o item | CHAVE PRIMÁRIA (PK) | [PCALCADASAPROVPAGC](PCALCADASAPROVPAGC.md) |
| CODALCADAITEM | NUMBER(10,0) | Código identificador do item da alçada | CHAVE PRIMÁRIA (PK) | — |
| CODPARCEIRO | NUMBER(10,0) | Código do parceiro pra qual foi definida a alçada | OPERACIONAL | — |
| CODFUNC | NUMBER(10,0) | Código do usuário pra qual será destinado o item da alçada | OPERACIONAL | — |
| DTALCADADIA | DATE | Data do item da alçada referente ao dia | OPERACIONAL | — |
| VLLIMITELANC | NUMBER(16,4) | Valor limite permitido por lançamento (valor máximo do título a pagar permitido a autorizar) | OPERACIONAL | — |
| VLLIMITELANCTOTAL | NUMBER(16,4) | Valor limite acumulado total de lançamento permitidos a serem autorizados | OPERACIONAL | — |
| CODFUNCCAD | NUMBER(10,0) | Código usuário que cadastrou os itens da alçada | OPERACIONAL | — |
| DTCAD | DATE | Data em que o item da alçada foi cadastrado | OPERACIONAL | — |
| CODFUNCULTALT | NUMBER(10,0) | Código do usuário que alterou os dados dos itens da alçada pela última vez | OPERACIONAL | — |
| DTULTALT | DATE | Data em que o item foi alterado pela ultima vez | OPERACIONAL | — |
| TIPOPARCEIRO | VARCHAR2(1) | Tipo do parceiro pra qual será permitido autorizar pagamento (F, R, C, O ou Nulo) | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
