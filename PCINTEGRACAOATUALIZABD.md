# 📊 Tabela: PCINTEGRACAOATUALIZABD

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATAHORAEXECUCAO | DATE | Data e hora da execução | OPERACIONAL | — |
| ID | NUMBER(10,0) | Coluna sequencial ID | CHAVE PRIMÁRIA (PK) | — |
| MATRICULA | NUMBER(8,0) | Matricula do usuário que fez a integração | OPERACIONAL | — |
| MAQUINA | VARCHAR2(50) | Hostname que fez a integração | OPERACIONAL | — |
| IP | VARCHAR2(60) | HostAddress que fez a integração | OPERACIONAL | — |
| JSON | CLOB | JSON que fez a integração | OPERACIONAL | — |
| OPCOES | VARCHAR2(50) | Tabela e coluna que foram alteradas na integração | OPERACIONAL | — |
| QTDREGISTROSATUALIZADOS | NUMBER(8,0) | Quantidade de linhas alteradas | OPERACIONAL | — |
| QTDREGISTROSANTERIORES | NUMBER(8,0) | Quantidade de linhas solicitadas a para alteração | OPERACIONAL | — |
| NOVADATA | DATE | Data que foi alterada os dados | OPERACIONAL | — |
| VERSAOROTINA | VARCHAR2(60) | Nome e versão da rotina que fez o registro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
