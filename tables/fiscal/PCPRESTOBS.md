# 📊 Tabela: PCPRESTOBS

> **Descrição (Oracle):** Tabela de observações de títulos a receber

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação de venda. | CHAVE PRIMÁRIA (PK) | — |
| PREST | VARCHAR2(2) | Parcela do título. | CHAVE PRIMÁRIA (PK) | — |
| PENDENCIA | VARCHAR2(1) | Título tem pendência? | OPERACIONAL | — |
| OBSACERTO | VARCHAR2(2000) | Observações de acerto. | OPERACIONAL | — |
| OBSGERAIS | VARCHAR2(2000) | Observações Cadastradas pelo Usuário. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
