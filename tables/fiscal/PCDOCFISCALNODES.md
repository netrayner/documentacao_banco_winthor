# 📊 Tabela: PCDOCFISCALNODES

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IP | VARCHAR2(15) | IP da máquina onde está o DocFiscal | CHAVE PRIMÁRIA (PK) | — |
| HOSTNAME | VARCHAR2(60) | Nome da máquina onde está o DocFiscal. | CHAVE PRIMÁRIA (PK) | — |
| PORT | NUMBER(5,0) | Porta em que a instancia do esta rodando. | OPERACIONAL | — |
| DATA_STARTUP | DATE | Data e Hora que instancia entrou no cluster. | OPERACIONAL | — |
| STATUS | VARCHAR2(7) | Situação do perfil da instancia. | OPERACIONAL | — |
| PERFIL | VARCHAR2(6) | Indica qual perfil a instancia assumiu. | OPERACIONAL | — |
| DATASTATUS | DATE | Data e hora que o status foi atualizado. | OPERACIONAL | — |
| LAST_CHECK | DATE | Data e hora da última checagem. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
