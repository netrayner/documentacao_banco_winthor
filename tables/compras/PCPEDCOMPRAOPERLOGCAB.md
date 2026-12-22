# 📊 Tabela: PCPEDCOMPRAOPERLOGCAB

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(15,0) | Número do Pedido | CHAVE PRIMÁRIA (PK) | — |
| DTPED | DATE | Data do Pedido | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do Fornecedor | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| CODUSUARIO | NUMBER(8,0) | Matrícula do Funcionário | OPERACIONAL | — |
| INTEGRADORA | NUMBER(6,0) | Código da Integradora | OPERACIONAL | — |
| SITUACAO | VARCHAR2(1) | Situação | OPERACIONAL | — |
| DTGERARQPED | DATE | Dt. Geração Arquivo Pedido | OPERACIONAL | — |
| ARQUIVOPED | VARCHAR2(200) | Nome Arquivo Pedido | OPERACIONAL | — |
| NUMTRANSVENDAORIGINAL | NUMBER(10,0) | Número da transação de venda original | OPERACIONAL | — |
| NUMPEDORIGINAL | NUMBER(10,0) | Número do Pedido Original | OPERACIONAL | — |
| ENVIAPREPEDIDOAPI | VARCHAR2(1) | Envia Pré-Pedido para a API | OPERACIONAL | — |
| MODALIDADE | VARCHAR2(1) | Modalidade do Pedido (C - Compra ou V - Venda) | OPERACIONAL | — |
| CODSERVICOEDI | NUMBER(6,0) | Código do Serviço de EDI | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
