# 📊 Tabela: PCPERFILLIB

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| PERFILID | NUMBER(10,0) | ID do Perfil | CHAVE PRIMÁRIA (PK) | [PCPERFIL](PCPERFIL.md) |
| CODTABELA | NUMBER(22,0) | Código da Tabela | CHAVE PRIMÁRIA (PK) | — |
| CODIGON | NUMBER(22,0) | Código Numérico | CHAVE PRIMÁRIA (PK) | — |
| CODIGOA | VARCHAR2(40) | Código do Cadastro | CHAVE PRIMÁRIA (PK) | — |
| CODFUNC_LIB | NUMBER(22,0) | Matrícula do Usuário que efetuou a liberação | OPERACIONAL | — |
| DATALIB | TIMESTAMP(6) | Data da Liberação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
