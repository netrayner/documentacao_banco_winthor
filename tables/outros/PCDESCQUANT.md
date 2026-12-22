# 📊 Tabela: PCDESCQUANT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| INICIOINTERVALO | NUMBER(10,4) | Sem descrição | OPERACIONAL | — |
| FIMINTERVALO | NUMBER(10,4) | Sem descrição | OPERACIONAL | — |
| PERCDESC | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| DTINICIO | DATE | Sem descrição | OPERACIONAL | — |
| DTFIM | DATE | Sem descrição | OPERACIONAL | — |
| CODPRACA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PERCDESCVRJ | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| PERCDESCVP | NUMBER(10,4) | Sem descrição | OPERACIONAL | — |
| PERCDESCFINVV | NUMBER(10,4) | Sem descrição | OPERACIONAL | — |
| PERCDESCFINVP | NUMBER(10,4) | Sem descrição | OPERACIONAL | — |
| PERDESCMAX | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| TIPODESCONTO | VARCHAR2(1) | Indica o tipo de desconto. | OPERACIONAL | — |
| CODPLPAGMAX | NUMBER(4,0) | Indica o Plano de Pagamento máximo para desconto por volume. | OPERACIONAL | — |
| CREDITASOBREPTABELA | VARCHAR2(1) | Indica se Credita RCA na venda com preço maior que o preço com desconto por volume automático. | OPERACIONAL | — |
| PRIORITARIA | VARCHAR2(1) | Indica se esta campanha é exclusiva e prioritária. Caso exista mais de uma prioritária será utilizada a que tiver o maior percentual de desconto. | OPERACIONAL | — |
| QUESTIONAUSOPRIORITARIA | VARCHAR2(1) | Indica se será questionado o uso da política exclusiva e prioritária na inclusão do pedido de venda. | OPERACIONAL | — |
| ENVIAFV | VARCHAR2(1) | Indica se envia para o força de venda. | OPERACIONAL | — |
| CODDESCONTO | NUMBER(8,0) | Indica o código do desconto.\|Campo do tipo numérico, de tamanho 8, sem casas decimais. | CHAVE PRIMÁRIA (PK) | — |
| APENASPLPAGMAX | VARCHAR2(1) | Utiliza politica de desconto somente no plano de pagamento. | OPERACIONAL | — |
| APLICAFAMILIAPRODUTOS | VARCHAR2(1) | Aplicar a familia de produtos pelo código do produto principal cadastrado na rotina 203. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código filial da empresa. | OPERACIONAL | — |
| BASECREDDEBRCA | VARCHAR2(1) | Altera base para cálculo de débito/crédito de RCA | OPERACIONAL | — |
| CODGRUPOREST | NUMBER(6,0) | Tipo de grupo (GR=Rca) (CL=Cliente) | OPERACIONAL | — |
| TIPOGRUPOREST | VARCHAR2(2) | Código do grupo | OPERACIONAL | — |
| CLASSEVENDA | VARCHAR2(1) | Classe de venda | OPERACIONAL | — |
| APLICAOPERLOG | VARCHAR2(1) | Aplicar no Operador Logistico | OPERACIONAL | — |
| APLICAPEDELET | VARCHAR2(1) | Aplicar no pedido Eletrônico | OPERACIONAL | — |
| CODCONDICAOVENDA | NUMBER(6,0) | Condição de Venda | OPERACIONAL | — |
| TIPOFV | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CONSIDERACALCGIROMEDIC | VARCHAR2(1) | Considerar calculo de giro para medicamento. | OPERACIONAL | — |
| CODLINHAPROD | NUMBER(6,0) | Cód. Linha Produto | OPERACIONAL | — |
| PERCOMMINT | NUMBER(10,4) | Per.Com. Vendedor Interno | OPERACIONAL | — |
| PERCOMREP | NUMBER(10,4) | Per.Com. Representante | OPERACIONAL | — |
| PERCOMEXT | NUMBER(10,4) | Per.Com. Vendedor Interno | OPERACIONAL | — |
| CODPROMOCAOMED | NUMBER(9,0) | Cód. Promoção Med. | OPERACIONAL | — |
| SYNCFV | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
