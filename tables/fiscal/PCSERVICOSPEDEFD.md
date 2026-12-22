# 📊 Tabela: PCSERVICOSPEDEFD

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSERVICO | NUMBER(8,0) | Código do serviço que faz vinculo com a PCLANC | OPERACIONAL | — |
| CODCONSTCIVIL | NUMBER(2,0) | Prestação de Serviços em obra de Construção Civil | OPERACIONAL | — |
| CODTIPOSERVICO | VARCHAR2(9) | CLASSIFICAÇÃO DE SERVIÇOS PRESTADOS MEDIANTE CESSÃO DE MÃO DE OBRA/EMPREITADA | OPERACIONAL | — |
| SERIENF | VARCHAR2(5) | Série na nota fiscal de serviço | OPERACIONAL | — |
| CODCNAE | VARCHAR2(8) | Código do CNAE do serviço sujeito a incidência da CPRB | OPERACIONAL | — |
| VALORBRUTONF | NUMBER(14,2) | Valor bruto da nota fiscal | OPERACIONAL | — |
| VALORMATERIAL | NUMBER(14,2) | Valor dos Materiais e Equipamento | OPERACIONAL | — |
| VALORALIMENTACAO | NUMBER(14,2) | Valor da Alimentação | OPERACIONAL | — |
| VALORTRANSPORTE | NUMBER(14,2) | Valor do Transporte | OPERACIONAL | — |
| VALORBASERETENCAO | NUMBER(14,2) | Valor base da Retenção | OPERACIONAL | — |
| PERCRETENCAO | NUMBER(14,2) | Percentual da Retenção | OPERACIONAL | — |
| VALORRETANTESDEDU | NUMBER(14,2) | Valor da Retenção antes da Dedução dos Valores da Subcontratada | OPERACIONAL | — |
| VALORRETEMPSUBCONTRA | NUMBER(14,2) | Valor da Retenção da empresa Subcontratada | OPERACIONAL | — |
| VALORRETIDO | NUMBER(14,2) | Valor Retido | OPERACIONAL | — |
| VALORADICIONAL | NUMBER(14,2) | Valor Adicional | OPERACIONAL | — |
| VALORSERVAPOS15ANOS | NUMBER(14,2) | Valor do serviço aposentadoria especial 15 anos | OPERACIONAL | — |
| VALORSERVAPOS20ANOS | NUMBER(14,2) | Valor do serviço aposentadoria especial 20 anos | OPERACIONAL | — |
| VALORSERVAPOS25ANOS | NUMBER(14,2) | Valor do serviço aposentadoria especial 25 anos | OPERACIONAL | — |
| VALORRETNAOEFETCONTRATANTE | NUMBER(14,2) | Valor da Retenção que deixou de ser efetuada pelo contratante | OPERACIONAL | — |
| VALORRETADINAOEFETCONTRATANTE | NUMBER(14,2) | Valor da Retenção Adicional que deixou de ser efetuada pelo contratante | OPERACIONAL | — |
| NUMINSCSUBCONTRATANTE | VARCHAR2(30) | Número da inscrição do Subcontratante | OPERACIONAL | — |
| SERIENFSUBCONTRATANTE | VARCHAR2(5) | Série da NF  da empresa Subcontratada | OPERACIONAL | — |
| NUMDOCSUBCONTRATANTE | VARCHAR2(30) | Número do Documento  da empresa Subcontratada | OPERACIONAL | — |
| DTEMISSAONFSUBCONTRATANTE | DATE | Data de emissão NF  da empresa Subcontratada | OPERACIONAL | — |
| VALORBRUTONFSUBCONTRATANTE | NUMBER(14,2) | Valor Bruto  da empresa Subcontratada | OPERACIONAL | — |
| VALORBASERETSUBCONTRATANTE | NUMBER(14,2) | Valor da Base da Retenção  da empresa Subcontratada | OPERACIONAL | — |
| VALORRETSUBCONTRATANTE | NUMBER(14,2) | Valor da Retenção Subcontratada | OPERACIONAL | — |
| CODTIPOSERVSUBCONTRATANTE | VARCHAR2(8) | Tipo de Serviços da Subcontratada | OPERACIONAL | — |
| TIPOPROCESSO | VARCHAR2(30) | Tipo do processo | OPERACIONAL | — |
| NUMPROCESSO | VARCHAR2(30) | Número processo | OPERACIONAL | — |
| VALORRETENCAO | NUMBER(14,2) | Valor da retenção | OPERACIONAL | — |
| CODINDICSUSPENSAO | VARCHAR2(14) | código indice supensão | OPERACIONAL | — |
| NUMPROCESSOADIC | VARCHAR2(30) | número processo adicional | OPERACIONAL | — |
| TIPOPROCESSOADIC | VARCHAR2(30) | tipo processo adicional | OPERACIONAL | — |
| CODINDICSUSPENSAOADIC | VARCHAR2(14) | código indice supensão adicional | OPERACIONAL | — |
| VALORINSSNAORETIDO | NUMBER(14,2) | Valor de INSS não retido | OPERACIONAL | — |
| HOUVEVALORRETENCAOINSS | VARCHAR2(1) | Houve valor retenção de INSS | OPERACIONAL | — |
| CODIGONACIONALDEOBRAS | VARCHAR2(12) | Informação do código nacional de obras | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
