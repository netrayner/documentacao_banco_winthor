# 📊 Tabela: PCAUTORI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NRAUTORIZACAO | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DATAAUTORIZACAO | DATE | Sem descrição | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODPROD | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PERCDESCAUTOR | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| DATA_UTILIZACAO | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCUTILIZ | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| STATUSUTILIZ | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PVENDAATUAL | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| PVENDIDO | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| EXCEDECOTA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODFUNCCADASTRO | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| GERADEBRCA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| INICIOINTERVALO | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| FIMINTERVALO | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| NUMCAIXA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NUMCUPOM | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| SERIEEQUIP | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| BASECREDDEBRCA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| OBS | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| QTVENDAECF | NUMBER(20,6) | Sem descrição | OPERACIONAL | — |
| AFETAPERDESC | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(16,0) | Sem descrição | OPERACIONAL | — |
| DTEXPORTACAOSERVINT | DATE | Sem descrição | OPERACIONAL | — |
| EXPORTADOSERVINT | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTIMPORTACAOSERVPRINC | DATE | Sem descrição | OPERACIONAL | — |
| IMPORTADOSERVPRINC | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERCOM | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| APENASPLPAGMAX | VARCHAR2(1) | Definir se esta autorização será valida para outros planos. | OPERACIONAL | — |
| CODFUNCCX | NUMBER(8,0) | Indica o código do funcionário do caixa. | OPERACIONAL | — |
| NUMPEDECF | NUMBER(10,0) | Indica o código do funcionário do caixa. | OPERACIONAL | — |
| NRAUTORIZACAOECF | NUMBER(10,0) | Indica o número de autorização do caixa. | OPERACIONAL | — |
| ENVIARFV | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| TIPOCONTACORRENTE | VARCHAR2(1) | Tipo de conta corrente movimentada: RCA, Supervisor ou Gerente | OPERACIONAL | — |
| NUMVERBA | NUMBER(8,0) | Nr. da verba atribuída a campanha. | OPERACIONAL | — |
| PERCCUSTFORNEC | NUMBER(12,4) | Percentual custeado pelo fornecedor. | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| NUMPEDSOLICITANTE | NUMBER(10,0) | Numero do pedido que solicitou aprovação automática de desconto. | OPERACIONAL | — |
| PVENDIDOSOLICITANTE | NUMBER(12,3) | Preço de venda solicitado para aprovação. | OPERACIONAL | — |
| NUMSEQITEMPED | NUMBER(20,0) | Numero de sequencia do item do pedido | OPERACIONAL | — |
| QTDSOLICITANTE | NUMBER(18,6) | Quantidade vendida no momento da criação do pedido de autorização de venda. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
