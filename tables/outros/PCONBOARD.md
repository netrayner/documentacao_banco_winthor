# 📊 Tabela: PCONBOARD

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODROTINA | NUMBER(6,0) | Código da Rotina | OPERACIONAL | — |
| VERIFICARADMIN | VARCHAR2(1) | Verificação se Onboard vai ser visualizado por qualquer usuário | OPERACIONAL | — |
| IDONBOARD | NUMBER(6,0) | Código do Onboard | CHAVE PRIMÁRIA (PK) | — |
| ULTIMAATUALIZACAO | DATE | Data da Última Atualização | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
