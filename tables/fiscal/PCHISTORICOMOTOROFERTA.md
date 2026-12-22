# 📊 Tabela: PCHISTORICOMOTOROFERTA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPEDECF | NUMBER(10,0) | Numero do Pedido gerado pelo caixa | CHAVE PRIMÁRIA (PK) | — |
| NUMCAIXA | NUMBER(4,0) | Numero do caixa | CHAVE PRIMÁRIA (PK) | — |
| DATA | NUMBER(8,0) | Data do pedido enviado ao motor de oferta | OPERACIONAL | — |
| DADOSMOTOROFERTA | CLOB | Armazena o Json de retorno do motor de oferta | OPERACIONAL | — |
| EXPORTADO | VARCHAR2(1) | Enviado para o servidor | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
