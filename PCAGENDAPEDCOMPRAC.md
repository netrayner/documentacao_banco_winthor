# 📊 Tabela: PCAGENDAPEDCOMPRAC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| ID | NUMBER(10,0) | Número Identificação do Agendamento | OPERACIONAL | — |
| DATA | DATE | Data do agendamento | CHAVE PRIMÁRIA (PK) | — |
| HORAINI | VARCHAR2(5) | Hora inicio do agendamento | CHAVE PRIMÁRIA (PK) | — |
| HORAFIM | VARCHAR2(5) | Hora fim do agendamento | CHAVE PRIMÁRIA (PK) | — |
| CODUSURCAD | NUMBER(8,0) | Código do usuário cadastro | OPERACIONAL | — |
| DATACAD | DATE | Data do cadastro | OPERACIONAL | — |
| CODUSURULTALT | NUMBER(8,0) | Código do usuário alteração | OPERACIONAL | — |
| DATAULTALT | DATE | Data da alteração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
