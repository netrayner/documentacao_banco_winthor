# 📊 Tabela: PCLICENCAHASH

> **Descrição (Oracle):** Integridade das tabelas envolvidas no processo de autenticação

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| LICENCA | VARCHAR2(32) | Hash da tabela PCLICENCA | OPERACIONAL | — |
| PRODUTO | VARCHAR2(32) | Hash da tabela PCLICENCAPRODUTO | OPERACIONAL | — |
| LICENCAPERFIL | VARCHAR2(32) | Hash da tabela PCLICENCAROTINA | OPERACIONAL | — |
| USUARIO | VARCHAR2(32) | Hash da tabela PCUSUARIOLICENCA | OPERACIONAL | — |
| SESSAO | VARCHAR2(32) | Hash da tabela PCUSUARIOSESSAO | OPERACIONAL | — |
| HASH | VARCHAR2(32) | Hash da tabela PCLICENCAHASH | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
