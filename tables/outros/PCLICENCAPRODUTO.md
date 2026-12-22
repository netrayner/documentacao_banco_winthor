# 📊 Tabela: PCLICENCAPRODUTO

> **Descrição (Oracle):** Definição dos produtos em que o cliente tem acesso

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| LICENCAID | VARCHAR2(100) | Identificador da licença | CHAVE PRIMÁRIA (PK) | — |
| FORMAVALIDACAO | NUMBER(1,0) | Forma que será validado | OPERACIONAL | — |
| TOTALUSUARIO | NUMBER(5,0) | Quantidade máxima de usuário conectados ao mesmo tempo | OPERACIONAL | — |
| CODPERFIL | NUMBER(6,0) | Código do perfil | CHAVE PRIMÁRIA (PK) | — |
| IDENTIFICADOR | VARCHAR2(100) | Identificador permitido | CHAVE PRIMÁRIA (PK) | — |
| DATAINICIAL | DATE | Data inícial permitido para o acesso | OPERACIONAL | — |
| DATAFINAL | DATE | Data final permitido para o acesso | OPERACIONAL | — |
| ACESSOTOTAL | VARCHAR2(1) | Se esta licença permite acesso a qualquer módulo | OPERACIONAL | — |
| ORDEM | NUMBER(5,0) | Ordem do registro no cadastro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
