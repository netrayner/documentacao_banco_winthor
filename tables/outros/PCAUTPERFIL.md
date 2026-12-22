# 📊 Tabela: PCAUTPERFIL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLI | NUMBER(6,0) | Código do cliente PC | CHAVE PRIMÁRIA (PK) | [PCAUTLICENCA](PCAUTLICENCA.md) |
| CODPERFIL | NUMBER(6,0) | Código do perfil do cliente | CHAVE PRIMÁRIA (PK) | — |
| CODMODULO | NUMBER(6,0) | Código do módulo do Winthor permitido o acesso | CHAVE PRIMÁRIA (PK) | — |
| CODROTINA | NUMBER(6,0) | Código da rotina do Winthor permitido o acesso | CHAVE PRIMÁRIA (PK) | — |
| PERFIL | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
