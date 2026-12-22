# 📊 Tabela: PCAUTUSUARIO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLI | NUMBER(6,0) | Código do cliente PC | CHAVE PRIMÁRIA (PK) | [PCAUTLICENCA](PCAUTLICENCA.md) |
| CODPERFIL | NUMBER(6,0) | Código do perfil do client | CHAVE PRIMÁRIA (PK) | — |
| TIPOBD | VARCHAR2(1) | Tipo do banco: Produção ou Teste | CHAVE PRIMÁRIA (PK) | — |
| QUANTIDADE | NUMBER(6,0) | Quantidade de acesso por perfil | OPERACIONAL | — |
| DTEXPIRACAO | DATE | Data de expiração do perfil | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
