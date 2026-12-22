# 📊 Tabela: PCUSUARIOLICENCA

> **Descrição (Oracle):** Lista de usuário logados no WinThor

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| USUARIOID | VARCHAR2(32) | Identificador do usuário | OPERACIONAL | — |
| CODPERFIL | NUMBER(6,0) | Código do Perfil | OPERACIONAL | — |
| IDENTIFICADOR | VARCHAR2(100) | Identificador do device autorizado | OPERACIONAL | — |
| USUARIOWINTHOR | NUMBER(8,0) | Código do usuário no WinThor | OPERACIONAL | — |
| USUARIOOS | VARCHAR2(60) | Usuário logado no windows | OPERACIONAL | — |
| MAQUINA | VARCHAR2(60) | Dóminio e máquina do usuário | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
