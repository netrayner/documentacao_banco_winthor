# 📊 Tabela: PCESTCIAP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| QTPEDIDA | NUMBER(22,8) | Qtde Pedida de compra | OPERACIONAL | — |
| QTESTGER | NUMBER(22,8) | Qtde de estoque gerencial | OPERACIONAL | — |
| QTRESERV | NUMBER(22,8) | Quantidade Reservada | OPERACIONAL | — |
| VLCUSTOULTIMAENTRADA | NUMBER(18,6) | Custo da última entrada | OPERACIONAL | — |
| VLCUSTOFINANCEIRO | NUMBER(18,6) | Custo financeiro | OPERACIONAL | — |
| VLCUSTOULTIMAENTRADAANTERIOR | NUMBER(18,6) | Custo da ultima entrada anterior | OPERACIONAL | — |
| VLCUSTOFINANCEIROANTERIOR | NUMBER(18,6) | Custo financeiro anterior | OPERACIONAL | — |
| DATAHORAULTIMAENTRADA | DATE | Data e hora da ultima entrada | OPERACIONAL | — |
| DATAHORAULTIMAENTRADAANTERIOR | DATE | Data e hora da ultima entrada anterior | OPERACIONAL | — |
| QTULTIMAENTRADA | NUMBER(22,8) | Quantidade da ultima entrada | OPERACIONAL | — |
| TIPOMERCADORIA | VARCHAR2(2) | Tipo de mercadoria | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
