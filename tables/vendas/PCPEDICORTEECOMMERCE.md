# 📊 Tabela: PCPEDICORTEECOMMERCE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Identificador de registro | CHAVE PRIMÁRIA (PK) | — |
| NUMPED | NUMBER(10,0) | Número do pedido no winthor | OPERACIONAL | — |
| NUMPEDWEB | NUMBER(10,0) | Número do pedido no e-commerce | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial no winthor | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Tipo de alteração no pedido (I, A ou E) | OPERACIONAL | — |
| QT | NUMBER(18,6) | Quantidade do item do pedido | OPERACIONAL | — |
| PVENDA | NUMBER(18,6) | Preço de venda do item | OPERACIONAL | — |
| PVENDAORIGINAL | NUMBER(18,6) | Preço de venda original, antes da alteração | OPERACIONAL | — |
| DTALTERACAO | DATE | Data da alteração | OPERACIONAL | — |
| SITUACAO | VARCHAR2(1) | Situação (S/N), enviado para o e-commerce ou não | OPERACIONAL | — |
| CAPTURA | VARCHAR2(2) | Indica se registro é de captura | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
