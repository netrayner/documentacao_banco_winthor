# 📊 Tabela: PCPEDITEMP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| TIPOINTEGRACAO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| OBSERVACAO_PC | VARCHAR2(300) | Sem descrição | OPERACIONAL | — |
| NUMPEDCLI | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| NUMPEDRCA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| QT | NUMBER(20,6) | Sem descrição | OPERACIONAL | — |
| QT_FATURADA | NUMBER(20,6) | Sem descrição | OPERACIONAL | — |
| PVENDA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PTABELA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERDESC | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Sem descrição | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(16,0) | Sem descrição | OPERACIONAL | — |
| CODCERTIFIC | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFILIALRETIRA | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| COMPLEMENTO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODPROMOCAO | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| PRAZOMEDIO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| LOCALIZACAO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| PBONIFIC | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CODDEGUSTACAO | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| PESOBRUTO | NUMBER(7,3) | Sem descrição | OPERACIONAL | — |
| EANCODPROD | NUMBER(14,0) | Sem descrição | OPERACIONAL | — |
| CODNAOATENDIMENTO | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| OBSINTEGRACAO1 | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| OBSINTEGRACAO2 | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| NUMPEDWEB | NUMBER(15,0) | Sem descrição | OPERACIONAL | — |
| TRANSACAO | NUMBER(10,0) | Indica o número da transação. | OPERACIONAL | — |
| IDVENDA | NUMBER(6,0) | Recebe o identificador da venda. | OPERACIONAL | — |
| INTEGRADORA | NUMBER(6,0) | Recebe o código da integradora de dados. | OPERACIONAL | — |
| CODRETORNO | NUMBER(3,0) | Codigo de retorno da tabela pcretornoimportarvendas | OPERACIONAL | — |
| COMISSAOATIM | NUMBER(18,6) | Comissao de ganho da Aplic. | OPERACIONAL | — |
| TIPOENTREGA | VARCHAR2(2) | Tipo de Entrega | OPERACIONAL | — |
| CODRETORNOS | VARCHAR2(100) | Códigos de retornos | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de inclusão do registro | OPERACIONAL | — |
| CODPRODCESTA | NUMBER(6,0) | Código do produto cesta | OPERACIONAL | — |
| BONIFIC | VARCHAR2(1) | Identifica se o item é bonificado | OPERACIONAL | — |
| FATORCONVERSAO | NUMBER(18,6) | Fator de conversão da quantidade e preço | OPERACIONAL | — |
| IDKITPRODUTO | VARCHAR2(30) | ID do kit do produto que e retornado pela InfraCommerce/Unilever | OPERACIONAL | — |
| MOVIMENTACONTACORRENTERCA | VARCHAR2(2) | Movimenta conta corrente RCA parar pedidos WEB | OPERACIONAL | — |
| PORIGINAL | NUMBER(22,6) | Preço de venda original | OPERACIONAL | — |
| QTUNITEMB | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| IDREMESSAWEB | NUMBER(22,0) | id da remessa web quando pedido for multi remessa | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Define a filial winthor do item do pedido ecommerce | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
