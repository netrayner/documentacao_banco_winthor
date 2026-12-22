# 📊 Tabela: PCAUTHASH

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLI | NUMBER(6,0) | Código do cliente PC | CHAVE PRIMÁRIA (PK) | [PCAUTLICENCA](PCAUTLICENCA.md) |
| AUTLICENCA | VARCHAR2(32) | Tabela de autenticação de Licença | OPERACIONAL | — |
| AUTCNPJ | VARCHAR2(32) | Tabela de autenticação de CNPJ | OPERACIONAL | — |
| AUTUSUARIO | VARCHAR2(32) | Tabela de autenticação de usuário | OPERACIONAL | — |
| AUTPERFIL | VARCHAR2(32) | Tabela de autenticação de perfil | OPERACIONAL | — |
| CODIGOHASH | VARCHAR2(32) | Sem descrição | OPERACIONAL | — |
| CODIGOHASHFULL | VARCHAR2(32) | Sem descrição | OPERACIONAL | — |
| AUTPARAMETRO | VARCHAR2(32) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
