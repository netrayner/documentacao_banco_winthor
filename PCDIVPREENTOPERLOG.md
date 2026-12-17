# 📊 Tabela: PCDIVPREENTOPERLOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSENT | NUMBER(10,0) | Transação de Entrada | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQDIVPREENT | NUMBER(10,0) | Num. Seq. Divergência | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(10,0) | Código do Produto | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Número do Lote | OPERACIONAL | — |
| NUMPED | NUMBER(9,0) | Número do Pedido | OPERACIONAL | — |
| PRECOFABRICA | NUMBER(18,6) | Preço Fábrica | OPERACIONAL | — |
| PRECOBRUTOPEDIDO | NUMBER(18,6) | Preço Bruto Pedido | OPERACIONAL | — |
| PERCDESCPEDIDO | NUMBER(18,6) | Percentual Desconto Pedido | OPERACIONAL | — |
| PRECOLIQUIDOPEDIDO | NUMBER(18,6) | Preço Liquido Pedido | OPERACIONAL | — |
| QTDEPEDIDO | NUMBER(20,6) | Quantidade Pedido | OPERACIONAL | — |
| PRECOBRUTONOTA | NUMBER(18,6) | Preço Bruto Nota Fiscal | OPERACIONAL | — |
| PERCDESCNOTA | NUMBER(18,6) | Percentual Desconto Nota Fiscal | OPERACIONAL | — |
| PRECOLIQUIDONOTA | NUMBER(18,6) | Preço Líquido Nota Fiscal | OPERACIONAL | — |
| QTDENOTA | NUMBER(20,6) | Quantidade Nota Fiscal | OPERACIONAL | — |
| VLTOTALDIVERGENCIA | NUMBER(18,2) | Valor Total da Divergência | OPERACIONAL | — |
| APROVADO | VARCHAR2(1) | Aprovado | OPERACIONAL | — |
| VLTOTALAPROVADO | NUMBER(18,2) | Valor Total Aprovado | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Código da Conta | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data da Inclusão | OPERACIONAL | — |
| CODFUNCINCLUSAO | NUMBER(8,0) | Código Funcionário Inclusão | OPERACIONAL | — |
| DTAPROVACAO | DATE | Data Aprovação | OPERACIONAL | — |
| CODFUNCAPROVACAO | NUMBER(8,0) | Código Funcionário Aprovação | OPERACIONAL | — |
| HISTORICO | VARCHAR2(4000) | Histórico | OPERACIONAL | — |
| CODFLUXO | NUMBER(6,0) | Código do Fluxo | OPERACIONAL | — |
| CONTROLE | NUMBER(1,0) | Controle de Atualização | OPERACIONAL | — |
| NUMSEQ | NUMBER(10,0) | Num. Seq. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
