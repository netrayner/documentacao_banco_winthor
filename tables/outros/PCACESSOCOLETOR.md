# 📊 Tabela: PCACESSOCOLETOR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODROTINA | NUMBER(10,0) | Código da rotina do coletor | OPERACIONAL | — |
| CODPERMISSAO | NUMBER(10,0) | Código da permissão da rotina | OPERACIONAL | — |
| CODUSUARIO | NUMBER(8,0) | Código do usuário | CHAVE ESTRANGEIRA (FK) | [PCEMPR](../core/PCEMPR.md) |
| ACESSO | VARCHAR2(1) | Se o usuário tem acesso ou não | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
