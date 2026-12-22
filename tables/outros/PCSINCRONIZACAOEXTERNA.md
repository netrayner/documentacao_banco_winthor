# 📊 Tabela: PCSINCRONIZACAOEXTERNA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DESTINO | VARCHAR2(255) | Destino dos dados | OPERACIONAL | — |
| TIPOSINCRONIZACAO | VARCHAR2(255) | Tipo de sincronização | OPERACIONAL | — |
| QTDEREGISTROS | NUMBER(8,0) | Quantidade de registros a serem sincronizados | OPERACIONAL | — |
| QTDESINCRONIZADA | NUMBER(8,0) | Quantidade de registros já sincronizados | OPERACIONAL | — |
| SINCRONIZADO | CHAR(1) | Se a sincronizacao já foi concluida | OPERACIONAL | — |
| CNPJ | VARCHAR2(255) | Cnpj da empresa que esta sincronizando | OPERACIONAL | — |
| LIBERADO | CHAR(1) | Se os dados sincronizados estão liberados para uso | OPERACIONAL | — |
| CODSINCRONIZACAO | NUMBER(10,0) | Código identificador da sincronização | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
