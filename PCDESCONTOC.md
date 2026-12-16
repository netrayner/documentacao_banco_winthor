# 📊 Tabela: PCDESCONTOC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Indica o código da campanha de desconto. | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(40) | Indica a descrição da campanha de desconto. | OPERACIONAL | — |
| DTINICIO | DATE | Indica a data de início de vigência da campanha de desconto. | OPERACIONAL | — |
| DTFIM | DATE | Indica a data final Data final de vigência da campanha de desconto. | OPERACIONAL | — |
| TIPOPATROCINIO | VARCHAR2(1) | Indica o tipo de patrocínio da campanha. | OPERACIONAL | — |
| TIPOCAMPANHA | VARCHAR2(3) | Indica o tipo de campanha. | OPERACIONAL | — |
| TIPODESCONTO | VARCHAR2(1) | Indica o tipo de desconto. | OPERACIONAL | — |
| UTILIZACODPRODPRINC | VARCHAR2(1) | Indica se considera famílias de produtos. | OPERACIONAL | — |
| UTILIZACODCLIPRINC | VARCHAR2(1) | Indica se considera redes de clientes. | OPERACIONAL | — |
| METODOLOGIA | VARCHAR2(400) | Indica o metodologia da campamha. | OPERACIONAL | — |
| SYNCFV | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NAODEBITCCRCA | VARCHAR2(1) | Indica se conceder a política de desconto não irá debitar do conta corrente do RCA | OPERACIONAL | — |
| CREDITAPOLITICA | VARCHAR2(2) | Indica se irá creditar no conta corrente do RCA o valor da diferença do desconto não concedido | OPERACIONAL | — |
| COMBOCONTINUO | VARCHAR2(2) | Identificador se a campanha de desconto faz parte do processo de combo | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial para Cadastro da Campanha | OPERACIONAL | — |
| ALTERARPTABELA | VARCHAR2(1) | Define se campanha altera o PTABELA | OPERACIONAL | — |
| PERCFORNEC | NUMBER(10,4) | Percentual custeado pelo fornecedor | OPERACIONAL | — |
| NUMVERBA | NUMBER(8,0) | Nr. da verba atribuída a campanha. | OPERACIONAL | — |
| PERCCUSTFORNEC | NUMBER(12,4) | Percentual custeado pelo fornecedor. | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
