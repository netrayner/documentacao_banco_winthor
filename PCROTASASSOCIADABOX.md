# 📊 Tabela: PCROTASASSOCIADABOX

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODASSOCIACAO | NUMBER(6,0) | Código da Associação | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(5) | Código da Filial | OPERACIONAL | — |
| CODBOX | NUMBER(6,0) | Código do Box Associado | OPERACIONAL | — |
| CODROTA | NUMBER(6,0) | Código da Rota Associada | OPERACIONAL | — |
| DTASSOCIACAO | DATE | Data da Associação | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de Alteração da Associação | OPERACIONAL | — |
| USUARIO_ALTERACAO | NUMBER(6,0) | Usuário que realizou alteração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
