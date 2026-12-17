# 📊 Tabela: PCMOTIVOFRETE

> **Descrição (Oracle):** Tabela utilizada nas rotinas rotinas 988 e 989 para gravar os motivos de alteração

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(4,0) | Código chave do motivo de alteração | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(40) | Descrição do motivo de alteração | OPERACIONAL | — |
| ROTINA | NUMBER(4,0) | Rotina que gravou o motivo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
