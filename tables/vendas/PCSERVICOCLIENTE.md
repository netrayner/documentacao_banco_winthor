# 📊 Tabela: PCSERVICOCLIENTE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CNPJ | VARCHAR2(50) | Cnpj do cliente | OPERACIONAL | — |
| CODSERVICO | NUMBER(10,0) | Código do serviço utilizado para consulta do cliente | CHAVE ESTRANGEIRA (FK) | [PCSERVICO](../outros/PCSERVICO.md) |
| ESTIMATIVAPORTE | VARCHAR2(50) | Estimativa de porte | OPERACIONAL | — |
| ESTIMATIVAQTDEFUNCIONARIOS | VARCHAR2(50) | Estimativa de quantidade de funcionários | OPERACIONAL | — |
| SCOREATIVIDADE | VARCHAR2(50) | Score da atividade | OPERACIONAL | — |
| ESTIMATIVAFAIXAFATURAMENTO | VARCHAR2(50) | Estimativa de faixa de faturamento | OPERACIONAL | — |
| NOMEFANTASIA | VARCHAR2(255) | Nome fantasia do cliente | OPERACIONAL | — |
| RAZAOSOCIAL | VARCHAR2(255) | Razão social do cliente | OPERACIONAL | — |
| CAPITALINVESTIMENTO | VARCHAR2(255) | Capital de investimento | OPERACIONAL | — |
| CODCLIENTE | NUMBER(10,0) | Identificador do cliente | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
