# 📊 Tabela: PCECOMMERCEB2BPCPEDI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPEDWEB | VARCHAR2(20) | Numero do Pedido Web | CHAVE PRIMÁRIA (PK) | — |
| CODAUXILIAR | VARCHAR2(30) | Codigo do Produto | CHAVE PRIMÁRIA (PK) | — |
| BONIFIC | VARCHAR2(3) | Tipo da Bonificacao | CHAVE PRIMÁRIA (PK) | — |
| QT | NUMBER(18,6) | Quantidade do Produto | OPERACIONAL | — |
| PVENDA | NUMBER(18,6) | Preco de Venda | OPERACIONAL | — |
| PTABELA | NUMBER(18,6) | Preco de Tabela | OPERACIONAL | — |
| DADOS | CLOB | Dados XML do Produto | OPERACIONAL | — |
| LOG | VARCHAR2(500) | Log de Integração Winthor (PROC) | OPERACIONAL | — |
| PROCESSADO | VARCHAR2(3) | Estado da Integracao do Registro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
