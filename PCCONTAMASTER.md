# 📊 Tabela: PCCONTAMASTER

> **Descrição (Oracle):** Tabela de Cadastro de Contas Master

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCONTAMASTER | NUMBER(10,0) | Identificador da conta master. | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(40) | Descrição da conta master. | OPERACIONAL | — |
| ORDENACAO | NUMBER(6,0) | Define o codigo do tipo de conta master. | OPERACIONAL | — |
| CODTIPOCONTA | NUMBER(6,0) | Ordenação de exibição das contas. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
