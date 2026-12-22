# 📊 Tabela: PCEMPRBIOMETRIA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| MATRICULA | NUMBER(8,0) | Matrícula do Usuário | CHAVE PRIMÁRIA (PK) | [PCEMPR](../core/PCEMPR.md) |
| CODFILIAL | VARCHAR2(2) | Código da Filial | CHAVE PRIMÁRIA (PK) | [PCFILIAL](../core/PCFILIAL.md) |
| MODELO_LEITOR | VARCHAR2(30) | Modelo do leitor | CHAVE PRIMÁRIA (PK) | — |
| DIGITALPOLEGAR | BLOB | Digital polegar | OPERACIONAL | — |
| DIGITALINDICADOR | BLOB | Digital indicador | OPERACIONAL | — |
| DIGITALMEDIO | BLOB | Digital médio | OPERACIONAL | — |
| DIGITALANELAR | BLOB | Digital anelar | OPERACIONAL | — |
| DIGITALMINIMO | BLOB | Digital mínimo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
