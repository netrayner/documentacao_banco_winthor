# 📊 Tabela: PCLOGTAE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODLOGTAE | NUMBER(8,0) | Identificador da tabela, | CHAVE PRIMÁRIA (PK) | — |
| CODFUNC | NUMBER(8,0) | Código do funcionário que solicitou a requisição com a API do TAE | CHAVE ESTRANGEIRA (FK) | [PCEMPR](../core/PCEMPR.md) |
| NUMVERBA | NUMBER(6,0) | Número da verba do contrato que estava em requisição com a API do TAE. | CHAVE ESTRANGEIRA (FK) | [PCVERBA](../financeiro/PCVERBA.md) |
| DATAINCLUSAO | DATE | Data da inclusão do registro na tabela. | OPERACIONAL | — |
| ENDPOINT | VARCHAR2(100) | End-point da API do TAE que foi requisitada. | OPERACIONAL | — |
| LOG | CLOB | Informações complementares do retorno da requisição da API do TAE. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
