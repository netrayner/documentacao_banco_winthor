# 📊 Tabela: PCTRIBUTACAO_FILTRO_PRODUTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO_TRIBUTACAO | NUMBER(10,0) | Código da tributação que vem da tabela PCTRIBUTACAO | OPERACIONAL | — |
| EXCECAO | VARCHAR2(1) | Define se o filtro se tata de uma exceção Sim (S) ou Não (N) | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Responsável por armazenar o código do produto | OPERACIONAL | — |
| DTCRIACAO | DATE | Data de criação do registro na tabela. | OPERACIONAL | — |
| DTULTALTER | DATE | Data da última alteração do registro na tabela. | OPERACIONAL | — |
| DTINATIVACAO | DATE | Data de inativação do registro. | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data de exclusão do lançamento. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
