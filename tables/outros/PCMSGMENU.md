# 📊 Tabela: PCMSGMENU

> **Descrição (Oracle):** Tabela de usuário recebe msg rotina descontinuada

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(6,0) | Código do registro. | CHAVE PRIMÁRIA (PK) | [PCROTDESCONTINUADAS](../vendas/PCROTDESCONTINUADAS.md) |
| MATRICULA | NUMBER(8,0) | Código da matricula. | CHAVE PRIMÁRIA (PK) | [PCEMPR](../core/PCEMPR.md) |
| ALERTAR | VARCHAR2(1) | Mostrar o alertar ao usuário. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
