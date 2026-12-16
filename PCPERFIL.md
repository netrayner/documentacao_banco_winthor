# 📊 Tabela: PCPERFIL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | ID do Perfil | CHAVE PRIMÁRIA (PK) | — |
| NOME | VARCHAR2(255) | Nome do Perfil | OPERACIONAL | — |
| ATIVO | CHAR(1) | Perfil Ativado | OPERACIONAL | — |
| IDESTADOTIMEZONE | NUMBER(22,0) | Identificador do timezone vinculado ao perfil. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
