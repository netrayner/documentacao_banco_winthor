# 📊 Tabela: PCLOGPEDIDOAPI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data de registro | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido | OPERACIONAL | — |
| POSICAO | VARCHAR2(1) | Posição do pedido | OPERACIONAL | — |
| OPERACAO | VARCHAR2(1) | Define qual o tipo de opeção está sendo acionado podendo ser inclusão, alteração e cancelamento | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Armazena os status do pedido, podendo ser aceito, rejeitado e processando | OPERACIONAL | — |
| JSON | CLOB | Armazena o objeto pedido de venda convertido em formato JSON | OPERACIONAL | — |
| CODCLI | NUMBER(10,0) | Código do cliente | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
