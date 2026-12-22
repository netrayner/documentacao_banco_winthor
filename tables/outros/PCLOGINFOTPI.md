# 📊 Tabela: PCLOGINFOTPI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSPAGDIGITAL | VARCHAR2(50) | Número identificador da transação | CHAVE PRIMÁRIA (PK) | — |
| DTCADASTRO | DATE | Data do cadastro do registro | OPERACIONAL | — |
| DTATUALIZACAO | DATE | Data da alteração do registro | OPERACIONAL | — |
| DTINICARTEIRADIGITAL | DATE | Data do inicio da consulta da carteira digital | OPERACIONAL | — |
| DTFIMCARTEIRADIGITAL | DATE | Data do fim da consulta da carteira digital | OPERACIONAL | — |
| DTINIGERACAOQRCODE | DATE | Data de inicio da geração dos dados de pagamento | OPERACIONAL | — |
| DTFIMGERACAOQRCODE | DATE | Data do fim da geração do dados de pagamento | OPERACIONAL | — |
| DTINISTATUSPAGAMENTO | DATE | Data do inicio da consulta do status de pagamento | OPERACIONAL | — |
| DTFIMSTATUSPAGAMENTO | DATE | Data do fim da consulta do status de pagamento | OPERACIONAL | — |
| CODROTINA | NUMBER(22,0) | Código da rotina | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(500) | Observações gerais do log | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
