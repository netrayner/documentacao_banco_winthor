# 📊 Tabela: PCTOKENSFISCAIS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODAUTORIZADOR | NUMBER(10,0) | Matricula do usuario que liberou o token | OPERACIONAL | — |
| CODUSUARIOAUTORIZADO | NUMBER(10,0) | Matricula do usuário que foi autorizado | OPERACIONAL | — |
| TOKEN | VARCHAR2(100) | Identificado do dispositivo que esta sendo liberado a acessar o Winthor | OPERACIONAL | — |
| STATUS | VARCHAR2(20) | Status do token(Valores: ATIVO/BLOQUEADO) | OPERACIONAL | — |
| PROCESSO | VARCHAR2(20) | Identificador do processo que o token terá acesso | OPERACIONAL | — |
| NUMSEQUENCIA | NUMBER(10,0) | Número de sequencia da tabela | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
