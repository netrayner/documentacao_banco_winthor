# 📊 Tabela: PCINT_ENVIO_ARMAZENAMENTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDENTIFICADOR | VARCHAR2(60) | Identificador interno do registro | OPERACIONAL | — |
| CODIGOINTERNO | VARCHAR2(20) | Número da transação | OPERACIONAL | — |
| NUMPEDIDO | VARCHAR2(20) | Número do pedido ou nota fiscal | OPERACIONAL | — |
| CODIGOPRODUTO | VARCHAR2(20) | Código do produto - Sistema corporativo | OPERACIONAL | — |
| IDSEQ | NUMBER(12,0) | Sequência do item (Ordem de impressão dos itens) | OPERACIONAL | — |
| BARRA | VARCHAR2(20) | Código de barra do produto | OPERACIONAL | — |
| IDENTIFICADORPEDIDO | VARCHAR2(12) | Identificador do pedido do packing | OPERACIONAL | — |
| NUMSERIE | VARCHAR2(20) | Para informar qual o número de série separado | OPERACIONAL | — |
| NUMEROLOTE | VARCHAR2(20) | Número do lote | OPERACIONAL | — |
| DTVALIDADE | DATE | Data de validade | OPERACIONAL | — |
| DTFABRICACAO | DATE | Data de fabricação | OPERACIONAL | — |
| QTDE | NUMBER(22,6) | Determina a quantidade armazena do produto | OPERACIONAL | — |
| QTAVARIA | NUMBER(22,6) | Determina a quantidade avariada do produto | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Determina se o status da linha do registro, podendo o status definir se houve integração, se houve erro na tentativa de integração ou se está aguardando integração | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(500) | Observação a ser gravada quanto a integração resultar em erro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
