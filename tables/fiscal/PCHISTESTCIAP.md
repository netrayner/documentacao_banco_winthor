# 📊 Tabela: PCHISTESTCIAP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(12,0) | Chave única da tabela | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| QTPEDIDA | NUMBER(22,8) | Qtde pedida de compra | OPERACIONAL | — |
| QTESTGER | NUMBER(22,8) | Qtde de estoque gerencial | OPERACIONAL | — |
| QTRESERV | NUMBER(22,8) | Qtde reservada | OPERACIONAL | — |
| DATA | DATE | Data da inclusão | OPERACIONAL | — |
| VLCUSTOULTIMAENTRADA | NUMBER(18,6) | Custo da última entrada do CIAP | OPERACIONAL | — |
| VLCUSTOFINANCEIRO | NUMBER(18,6) | Custo financeiro do CIAP | OPERACIONAL | — |
| VLCUSTOULTIMAENTRADAANTERIOR | NUMBER(18,6) | Custo da última entrada anterior do CIAP | OPERACIONAL | — |
| VLCUSTOFINANCEIROANTERIOR | NUMBER(18,6) | Custo financeiro anterior do CIAP | OPERACIONAL | — |
| DATAHORAULTIMAENTRADA | DATE | Data e hora da última entrada do CIAP | OPERACIONAL | — |
| DATAHORAULTIMAENTRADAANTERIOR | DATE | Data e hora da última entrada anterior do CIAP | OPERACIONAL | — |
| QTULTIMAENTRADA | NUMBER(22,8) | Qtde da última entrada do CIAP | OPERACIONAL | — |
| TIPOMERCADORIA | VARCHAR2(2) | Tipo de mercadoria do CIAP | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
