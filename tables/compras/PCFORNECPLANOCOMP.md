# 📊 Tabela: PCFORNECPLANOCOMP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFORNEC | NUMBER(6,0) | Código do fornecedor | CHAVE PRIMÁRIA (PK) | [PCFORNEC](../core/PCFORNEC.md) |
| CODCOMPRADOR | NUMBER(8,0) | Código do comprador | CHAVE PRIMÁRIA (PK) | — |
| CODPARCELA | NUMBER(6,0) | Código da parcela | CHAVE PRIMÁRIA (PK) | — |
| PRAZOMIN | NUMBER(4,0) | Prazo mínimo pagamento aceito no pedido de compra por comprador | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
