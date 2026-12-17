# 📊 Tabela: PCBONUSIVOLUME

> **Descrição (Oracle):** Tabela de Volumes Ref. PCBONUSI.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGOUMA | NUMBER(14,0) | Informa a UMA que pertence o volume. | OPERACIONAL | — |
| NUMBONUS | NUMBER(10,0) | Informa o numero da conferência de entrada. | OPERACIONAL | — |
| CODPROD | NUMBER(8,0) | Código do produto ref a PCPRODUT. | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Numero de lote informado pelo conferente. | OPERACIONAL | — |
| DTVALIDADE | DATE | Informe a data de vencimento do produto. | OPERACIONAL | — |
| TIPO | CHAR(1) | Quando o valor for "N" o produto será NORMAL, "A" igual a avaria. | OPERACIONAL | — |
| QTPECAS | NUMBER(4,0) | Informa a Quantidade de Peças Existentes no Volume | OPERACIONAL | — |
| QTENTRADA | NUMBER(18,6) | Informado na conferência, referente ao total do produto presente no volume. | OPERACIONAL | — |
| QTNF | NUMBER(18,6) | Informa a quantidade do produto referente na nota fiscal de entrada. | OPERACIONAL | — |
| ENDERECADO | CHAR(1) | Quando S informa que o volume foi endereçado, N informa que endereçamento esta pendente. | OPERACIONAL | — |
| CODMOTIVO | NUMBER(6,0) | O codigo do motivo da avaria referente a tabela PCTABDEV.CODDEVOL | OPERACIONAL | — |
| DTLANCAMENTO | DATE | Data do Lancamento do Bônus | OPERACIONAL | — |
| NUMVIAS | NUMBER(6,0) | Número da Vias do Bônus | OPERACIONAL | — |
| DTFECHAMENTO | DATE | Data do Fechamento | OPERACIONAL | — |
| CODFILIALESTOQUE | VARCHAR2(3) | Código Filial Estoque | OPERACIONAL | — |
| CODFILIALGESTAO | VARCHAR2(3) | Código Filial Gestão | OPERACIONAL | — |
| NUMOS | NUMBER(10,0) | Número OS | OPERACIONAL | — |
| CODENDERECO | NUMBER(8,0) | Código do endereço de destino | OPERACIONAL | — |
| CODFUNCCONFERENTE | NUMBER(8,0) | Código do conferênte do bônus | OPERACIONAL | — |
| DESCRICAOOCORRENCIA | VARCHAR2(60) | Descrição da ocorrência | OPERACIONAL | — |
| OCORRENCIAAUTORIZADA | CHAR(1) | Ocorrência autorizada | OPERACIONAL | — |
| MOTIVODAUTORIZACAOOCORRENCIA | VARCHAR2(100) | Motivo da autorização de ocorrência | OPERACIONAL | — |
| CODAGREGACAO | VARCHAR2(20) | Código de agregação. | OPERACIONAL | — |
| CODFUNCAUTORIOCORRENCIA | NUMBER(8,0) | Codigo do funcionario que autorizou a ocorrencia | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
