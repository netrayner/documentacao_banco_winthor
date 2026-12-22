# 📊 Tabela: PCLIBPERFIL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPERFIL | NUMBER(8,0) | Código do Perfil | CHAVE PRIMÁRIA (PK) | — |
| CODTABELA | NUMBER(4,0) | Código da tabela | CHAVE PRIMÁRIA (PK) | — |
| CODIGOA | VARCHAR2(40) | Código do tipo alfanumérico | CHAVE PRIMÁRIA (PK) | — |
| CODIGON | NUMBER(10,0) | Código do tipo numérico | CHAVE PRIMÁRIA (PK) | — |
| CODFUNC_LIB | NUMBER(8,0) | Código do usuário que realizou a liberação | OPERACIONAL | — |
| DATA_LIB | DATE | Data da liberação do acesso | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
