# 📊 Tabela: PCHIST

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODHIST | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| HISTORICO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| EXPORTA | VARCHAR2(1) | Indica se os clientes bloqueados com este histórico serão ou não exportados para o força de vendas. | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
