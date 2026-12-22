# 📊 Tabela: PCBIONEXOESTADO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| UF | VARCHAR2(2) | ID utilizado para realizar a chamada e identificador na conexão com o VoipMundo | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| CODPRACA | NUMBER(6,0) | Codigo da praça principal | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de inclusão do registro | OPERACIONAL | — |
| CODUSUARIOINC | NUMBER(8,0) | Código do usuário que incluiu o registro | OPERACIONAL | — |
| DTALTERACAO | DATE | Data da última alteração do registro | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código do usuário que alterou por último o registro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
