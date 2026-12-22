# 📊 Tabela: PCFORMAPGTOPEDIDOFVMANIF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPEDRCA | NUMBER(10,0) | Indica o número do pedido | OPERACIONAL | — |
| CODUSUR | NUMBER(10,0) | Indica o código do vendedor | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de inclusão do pedido | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Indica a cobrança | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Indica o plano de pagamento para determinada cobrança | OPERACIONAL | — |
| DTVENC | DATE | Indica a data de vencimento | OPERACIONAL | — |
| VALOR | NUMBER(18,6) | Indica o valor para a cobrança | OPERACIONAL | — |
| TIPOINTEGRACAO | NUMBER(4,0) | Indica o número de integração | OPERACIONAL | — |
| CNPJCREDCARTAO | VARCHAR2(20) | Indica o CNPJ da operadora do cartão de crédito | OPERACIONAL | — |
| NUMAUTORIZACAO | VARCHAR2(30) | Indica o número de autorização da operadora do cartão de crédito | OPERACIONAL | — |
| VLRTROCO | NUMBER(18,6) | Indica o valor de troco para a cobrança | OPERACIONAL | — |
| VLENTRADA | NUMBER(16,3) | Indica o valor da entrada para a forma de pagamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
