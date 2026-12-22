# 📊 Tabela: PCSETOR

> **Descrição (Oracle):** Tabela de Cadastro de setor dos funcionarios

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSETOR | NUMBER(6,0) | Código do setor | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(30) | Descrição do setor | OPERACIONAL | — |
| USAMYFROTA | VARCHAR2(1) | Indica se o setor será usado pelo  myfrota | OPERACIONAL | — |
| DTULTALTER | DATE | Data da última alteração | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
