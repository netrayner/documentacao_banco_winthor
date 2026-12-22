# 📊 Tabela: PCEMPR_CREDENTIAL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID_CREDENCIAL | NUMBER(15,0) | Código único da credencial | CHAVE PRIMÁRIA (PK) | — |
| MATRICULA | NUMBER(8,0) | Matrícula do usuário | CHAVE ESTRANGEIRA (FK) | [PCEMPR](../core/PCEMPR.md) |
| SECRET_HASH | VARCHAR2(64) | Código hash (Secret) com criptografia BCrypt | OPERACIONAL | — |
| SECRET_ULTIMOS4 | VARCHAR2(4) | Últimos 4 caracteres do código hash (Secret) sem criptografia | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Status da credencial | OPERACIONAL | — |
| DATA_CRIACAO | TIMESTAMP(8) | Data/hora de criação da credencial | OPERACIONAL | — |
| USUARIO_CRIACAO | NUMBER(8,0) | Matrícula do usuário que criar a credencial | CHAVE ESTRANGEIRA (FK) | [PCEMPR](../core/PCEMPR.md) |
| DATA_REVOGACAO | TIMESTAMP(8) | Data de revogação da credencial | OPERACIONAL | — |
| USUARIO_REVOGACAO | NUMBER(8,0) | Matrícula do usuário que revogou a credencial | CHAVE ESTRANGEIRA (FK) | [PCEMPR](../core/PCEMPR.md) |
| MOTIVO_REVOGACAO | VARCHAR2(1) | Motivo da revogação da credencial | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(200) | Observação do motivo da revogação da credencial | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
