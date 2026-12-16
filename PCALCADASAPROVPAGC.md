# 📊 Tabela: PCALCADASAPROVPAGC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODALCADA | NUMBER(10,0) | Código da alçada cadastrada | CHAVE PRIMÁRIA (PK) | — |
| DTINICIO | DATE | Data de início do de vigencia da alçada | OPERACIONAL | — |
| DTFIM | DATE | Data de fim do de vigencia da alçada | OPERACIONAL | — |
| CODFUNCCAD | NUMBER(10,0) | Código do funcionario que cadastrou a alçada | OPERACIONAL | — |
| DTCAD | DATE | Data de cadastro da alçada | OPERACIONAL | — |
| GERADOCOMDIAUTIL | VARCHAR2(1) | Determina se a alçada foi gerada em período utilizando dias uteis | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
