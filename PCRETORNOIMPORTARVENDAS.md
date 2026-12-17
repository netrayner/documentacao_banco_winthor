# 📊 Tabela: PCRETORNOIMPORTARVENDAS

> **Descrição (Oracle):** Tabela que armazena mensagens de retorno da package IMPORTARVENDAS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODRETORNO | NUMBER(3,0) | Código de retorno | CHAVE PRIMÁRIA (PK) | — |
| TIPORETORNO | VARCHAR2(1) | Tipo do retorno | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(1000) | Mensagem | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
