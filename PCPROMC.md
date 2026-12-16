# 📊 Tabela: PCPROMC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| DTINICIO | DATE | Sem descrição | OPERACIONAL | — |
| DTFIM | DATE | Sem descrição | OPERACIONAL | — |
| QTBRINDE | NUMBER(20,6) | Indica a quantidade de brinde. | OPERACIONAL | — |
| QTTOTVENDA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| OBS1 | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| OBS2 | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| MULTIPLO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| VARIOSBRINDE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| GRUPOCAMPANHA | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| PRODUTOPRINC | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODROTINA | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| TIPOCAMPANHA | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| VLTOTVENDA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CODATIV | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| TIPOTOTALPRODPRINC | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Indica o número da região | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(500) | Indica a observação. | OPERACIONAL | — |
| OBRIGAVENDAMIX | VARCHAR2(1) | Indica se obriga venda de todo o mix em campanha. | OPERACIONAL | — |
| CODSUPERVISOR | NUMBER(4,0) | Indica o código do supervisor. | OPERACIONAL | — |
| UTILIZAAUTOSERVICO | VARCHAR2(1) | Indica se utiliza auto serviço. | OPERACIONAL | — |
| USADEBCREDRCABRIND | VARCHAR2(1) | Movimentar contar corrente do RCA | OPERACIONAL | — |
| CODPROPRINC | NUMBER(6,0) | Código da campanha principal. Permite agrupar varias campanhas a uma só. | OPERACIONAL | — |
| CODGRUPORCA | NUMBER(8,0) | Código do grupo por RCA | OPERACIONAL | — |
| VLTOTVENDAMAX | NUMBER(18,6) | Valor máximo de total de venda | OPERACIONAL | — |
| RESTRICAOVALORMIN | NUMBER(18,6) | Restrição valor mínimo. | OPERACIONAL | — |
| RESTRICAOQTMIN | NUMBER(6,0) | Quantidade mínima. | OPERACIONAL | — |
| QTLIMITEBRINDE | NUMBER(6,2) | Campo para armazenar a quantidade limite para o brinde, com o objetivo de servir como limitador adicional para término de campanhas | OPERACIONAL | — |
| CLASSEVENDA | VARCHAR2(2) | Restringir uma campanha a uma determinada classe de venda | OPERACIONAL | — |
| SYNCFV | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| SITUACAO | VARCHAR2(1) | Ativo e Inativo | OPERACIONAL | — |
| DTINATIVACAO | DATE | Data de Inativação de registro | OPERACIONAL | — |
| USURINATIVACAO | NUMBER(8,0) | Usuário responsável pela inativação | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Código Auxiliar Embalagem | OPERACIONAL | — |
| BRINDEGRATIS | VARCHAR2(1) | Forma com que o brinde será oferecido | OPERACIONAL | — |
| TIPODESCONTOBRINDE | VARCHAR2(1) | Define se a política irá conceder um brinde ou se será desconto parcial. | OPERACIONAL | — |
| DESCONTOPARCIAL | NUMBER(18,6) | Define o percentual de desconto da campanha do item promocional. | OPERACIONAL | — |
| EXCLUSIVACLIFIDELIDADE | VARCHAR2(1) | Define se a política é exclusiva para clientes fidelidade. | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Coluna de identifição de alteração para integracao com PDV Supermercados | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
