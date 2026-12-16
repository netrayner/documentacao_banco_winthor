# 📊 Tabela: PCORCAVENDAICANC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMORCA | NUMBER(10,0) | Número orçamento | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código produto | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Número de sequencia | OPERACIONAL | — |
| PVENDA | NUMBER(19,6) | Preço de venda | OPERACIONAL | — |
| PTABELA | NUMBER(19,6) | Preço de tabela | OPERACIONAL | — |
| QT | NUMBER(20,6) | Quantidade | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(16,0) | Código de barras de uma embalagem. | OPERACIONAL | — |
| CODST | NUMBER(4,0) | Código da situação tributária do item | OPERACIONAL | — |
| DTABERTURA | DATE | Data abertura. | OPERACIONAL | — |
| NUMFICHAORIG | NUMBER(10,0) | Número de ficha origem. | OPERACIONAL | — |
| NUMFICHADEST | NUMBER(10,0) | Número de ficha destino. | OPERACIONAL | — |
| NUMORCADEST | NUMBER(10,0) | Número orçamento destino. | OPERACIONAL | — |
| DATACANC | DATE | Data cancelamento. | OPERACIONAL | — |
| CODFUNCCANC | NUMBER(8,0) | Código funcionário cancelamento. | OPERACIONAL | — |
| CODSUPERVLIBCANC | NUMBER(8,0) | Supervisor que autorizou o cancelamento do item. | OPERACIONAL | — |
| IMPRIMERESTAURANTE | VARCHAR2(1) | Embalagem permite impressão restaurante | OPERACIONAL | — |
| IMPRESSORESTAURANTE | VARCHAR2(1) | Status de impressão do item | OPERACIONAL | — |
| CODGARCOMCANC | NUMBER(8,0) | Código do garçom responsável pelo cancelamento de itens e mesas. | OPERACIONAL | — |
| TIPOCANCEL | VARCHAR2(1) | Tipo de cancelamento | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| CODIMP | NUMBER(6,0) | Cód. Cadastro de Impressão | OPERACIONAL | — |
| NUMSEQIMPRESSAO | NUMBER(6,0) | Núm. Sêq de Impressâo Restaurante | OPERACIONAL | — |
| MOTIVOCANC | VARCHAR2(120) | Motivo de cancelamento | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(48) | Última rotina que alterou a tabela | OPERACIONAL | — |
| DTENVIOSERVCARGA | DATE | Data de envio para o servidor de carga | OPERACIONAL | — |
| SITUACAO | VARCHAR2(20) | Situação do item se e cancelamento ou transferencia | OPERACIONAL | — |
| MD5PAF | VARCHAR2(200) | Hash das informações do PAFECF | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
