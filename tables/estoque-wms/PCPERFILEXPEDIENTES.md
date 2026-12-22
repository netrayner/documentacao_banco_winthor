# 📊 Tabela: PCPERFILEXPEDIENTES

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Identificador do expediente | CHAVE PRIMÁRIA (PK) | — |
| PERFILID | NUMBER(10,0) | Identificador com os dados do Perfil | CHAVE ESTRANGEIRA (FK) | [PCPERFIL](../outros/PCPERFIL.md) |
| HORAINICIAL | DATE | Hora inicial do expediente | OPERACIONAL | — |
| HORAFINAL | DATE | Hora final do expediente | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
