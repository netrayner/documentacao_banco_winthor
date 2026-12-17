# 📊 Tabela: PCAGENDAFUNCIONARIO

> **Descrição (Oracle):** Tabela de registro da agenda do funcionário responsável pela execução da ordem de serviço

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| MATRICULA | NUMBER(8,0) | Matrícula do Funcionário. | CHAVE PRIMÁRIA (PK) | — |
| NUMOS | NUMBER(6,0) | Ordem de Serviço para execução do serviço. | CHAVE PRIMÁRIA (PK) | — |
| NUMOSSERVICO | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | [PCORDEMSERVICOI](PCORDEMSERVICOI.md) |
| CODSERVICO | NUMBER(6,0) | Código do Serviço. | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Data de execução do serviço. | CHAVE PRIMÁRIA (PK) | — |
| HORAINICIO | NUMBER(2,0) | Hora de inicio da execução do serviço. | CHAVE PRIMÁRIA (PK) | — |
| MINUTOINICIO | NUMBER(2,0) | Minuto de inicio da execução do serviço. | CHAVE PRIMÁRIA (PK) | — |
| HORAFIM | NUMBER(2,0) | Hora final da execução do serviço. | OPERACIONAL | — |
| MINUTOFIM | NUMBER(2,0) | Minuto final da execução do serviço. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
