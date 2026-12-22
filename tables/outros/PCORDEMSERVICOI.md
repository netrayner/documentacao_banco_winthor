# 📊 Tabela: PCORDEMSERVICOI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMOSSERVICO | NUMBER(6,0) | Indica o número da OS de serviço. | CHAVE PRIMÁRIA (PK) | — |
| NUMOS | NUMBER(6,0) | Indica o número ordem de Serviço. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Indica o código do produto. | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Indica o código do funcionário. | OPERACIONAL | — |
| PRECO | NUMBER(24,6) | Indica o preço do serviço. | OPERACIONAL | — |
| DTINICIO | DATE | Indica a data e hora de inicio da execução do serviço. | OPERACIONAL | — |
| DTFINAL | DATE | Indica a data e hora final da execução do serviço. | OPERACIONAL | — |
| PERCALIQISSRETIDA | NUMBER(8,4) | Percentual de alíquota retenção ISS. | OPERACIONAL | — |
| RETERISS | VARCHAR2(1) | Se ISS retido sobre o valor do serviço prestado. | OPERACIONAL | — |
| PUNIT | NUMBER(24,6) | Preço unitário do serviço. | OPERACIONAL | — |
| TITULOLEVANTAMENTO | VARCHAR2(100) | titulo levantamento | OPERACIONAL | — |
| DETALHELEVANTAMENTO | VARCHAR2(4000) | detalhe do levantamento | OPERACIONAL | — |
| RETERINSSCPRB | VARCHAR2(1) | Reter INSS | OPERACIONAL | — |
| CODIGOINDICATIVOSUSPENSAO | VARCHAR2(14) | Código Indicativo de Suspensão | OPERACIONAL | — |
| CODDEPOSITO | NUMBER(10,0) | Código do depósito onde o estoque esta armazenado na filial | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
