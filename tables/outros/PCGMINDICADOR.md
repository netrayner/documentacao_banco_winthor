# 📊 Tabela: PCGMINDICADOR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código do indicador | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(100) | Descrição do indicador | OPERACIONAL | — |
| REGRACALCREALIZADO | VARCHAR2(3000) | Regra para calcular o realizado | OPERACIONAL | — |
| REGRACALCPREVISTO | VARCHAR2(1000) | Regra para calcular o previsto | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
