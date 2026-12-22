# 📊 Tabela: PCBRINDEFV

> **Descrição (Oracle):** Tabela de Brindes pelo Força de Venda

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPEDRCA | NUMBER(10,0) | Número do pedido | CHAVE PRIMÁRIA (PK) | [PCPEDCFV](PCPEDCFV.md) |
| CODUSUR | NUMBER(4,0) | Código do usuário | CHAVE PRIMÁRIA (PK) | [PCPEDCFV](PCPEDCFV.md) |
| CGCCLI | VARCHAR2(18) | CPF ou CNPJ do cliente | CHAVE PRIMÁRIA (PK) | [PCPEDCFV](PCPEDCFV.md) |
| DTABERTURAPEDPALM | DATE | Data da abertura do pedido no palmtop | CHAVE PRIMÁRIA (PK) | [PCPEDCFV](PCPEDCFV.md) |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| CODPROMOCAO | NUMBER(6,0) | Código da promoção do brinde | OPERACIONAL | — |
| QT | NUMBER(20,6) | Quantidade de itens | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
