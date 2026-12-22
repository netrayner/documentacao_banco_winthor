# 📊 Tabela: PCDEPARAPRODC5

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| SEQFAMILIA | NUMBER(11,0) | Sequencial familia | OPERACIONAL | — |
| SEQPRODUTO | NUMBER(11,0) | Sequencial produto | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto no Winthor | CHAVE PRIMÁRIA (PK) | — |
| CODAUXILIAR | NUMBER(20,0) | Codigo de barras do produto no Winthor | CHAVE PRIMÁRIA (PK) | — |
| ATIVO | VARCHAR2(1) | Indica se a linha esta ativa ou não | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
