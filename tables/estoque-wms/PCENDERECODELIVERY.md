# 📊 Tabela: PCENDERECODELIVERY

> **Descrição (Oracle):** Tabela para gravação de endereço e informações sobre a rotina 2081 de delivery do autosserviço.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFUNCCX | NUMBER(8,0) | CODFUNCCX | CHAVE PRIMÁRIA (PK) | — |
| NUMCAIXA | NUMBER(4,0) | NUMCAIXA | CHAVE PRIMÁRIA (PK) | — |
| SITUACAO | VARCHAR2(2) | SITUACAO | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | NUMCAR | OPERACIONAL | — |
| CPFCNPJ | VARCHAR2(18) | CPFCNPJ | OPERACIONAL | — |
| NOMECLIENTE | VARCHAR2(60) | NOMECLIENTE | OPERACIONAL | — |
| LOGRADOURO | VARCHAR2(40) | LOGRADOURO | OPERACIONAL | — |
| NUMERO | VARCHAR2(6) | NUMERO | OPERACIONAL | — |
| COMPLEMENTO | VARCHAR2(40) | COMPLEMENTO | OPERACIONAL | — |
| BAIRRO | VARCHAR2(40) | BAIRRO | OPERACIONAL | — |
| CIDADE | VARCHAR2(40) | CIDADE | OPERACIONAL | — |
| ESTADO | VARCHAR2(40) | ESTADO | OPERACIONAL | — |
| CEP | VARCHAR2(9) | CEP | OPERACIONAL | — |
| TELEFONE | VARCHAR2(20) | TELEFONE | OPERACIONAL | — |
| REFERENCIA | VARCHAR2(100) | REFERENCIA | OPERACIONAL | — |
| EMBALADOR | VARCHAR2(30) | EMBALADOR | OPERACIONAL | — |
| QTCAIXAS | NUMBER(3,0) | QTCAIXAS | OPERACIONAL | — |
| NUMCAIXAS | VARCHAR2(200) | NUMCAIXAS | OPERACIONAL | — |
| QTVOLRESF | NUMBER(3,0) | QTVOLRESF | OPERACIONAL | — |
| QTVOLCONG | NUMBER(3,0) | QTVOLCONG | OPERACIONAL | — |
| CODVEICULO | NUMBER(4,0) | CODVEICULO | OPERACIONAL | — |
| OBS | VARCHAR2(400) | OBS | OPERACIONAL | — |
| MATRICULAMOTORISTA | NUMBER(8,0) | MATRICULAMOTORISTA | OPERACIONAL | — |
| NUMPEDECF | NUMBER(10,0) | Número do pedido da venda feita no caixa. | CHAVE PRIMÁRIA (PK) | — |
| HORATENTATIVA | VARCHAR2(5) | Hora em que foi feita a tentativa da entrega. | OPERACIONAL | — |
| CODBAIRRODELIV | NUMBER(6,0) | Código do Bairro para entrega | OPERACIONAL | — |
| EXPORTADO | VARCHAR2(1) | Indicador se registro foi exportado. | OPERACIONAL | — |
| DATAENTREGA | DATE | Data de entrega | OPERACIONAL | — |
| PERIODODIAENTREGA | VARCHAR2(1) | Período do dia para entrega | OPERACIONAL | — |
| CODCIDADE | NUMBER(6,0) | Codigo da cidade | OPERACIONAL | — |
| EMAIL | VARCHAR2(60) | Email responsavel entrega | OPERACIONAL | — |
| IE | VARCHAR2(15) | Inscricao Estadual | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
