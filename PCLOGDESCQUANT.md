# 📊 Tabela: PCLOGDESCQUANT

> **Descrição (Oracle):** Tabela que armazenará os dados que forem excluídos da tabela PCDESCQUANT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Código do Produto. | OPERACIONAL | — |
| INICIOINTERVALO | NUMBER(10,4) | Quantidade inicial do item que terá desconto. | OPERACIONAL | — |
| FIMINTERVALO | NUMBER(10,4) | Quantidade final do item que terá desconto. | OPERACIONAL | — |
| PERCDESC | NUMBER(6,2) | Percentual de desconto. | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Código da Região que prevalecerá o desconto. | OPERACIONAL | — |
| DTINICIO | DATE | Data Início do período de vigência da política de desconto. | OPERACIONAL | — |
| DTFIM | DATE | Data Fim do período de vigência da política de desconto. | OPERACIONAL | — |
| CODPRACA | NUMBER(4,0) | Código da Praça que prevalecerá o desconto. | OPERACIONAL | — |
| PERCDESCVRJ | NUMBER(6,2) | Percentual de desconto Varejo. | OPERACIONAL | — |
| PERCDESCVP | NUMBER(10,4) | Percentual de desconto Venda a Prazo. | OPERACIONAL | — |
| PERCDESCFINVV | NUMBER(10,4) | Percentual de desconto financeiro venda a vista. | OPERACIONAL | — |
| PERCDESCFINVP | NUMBER(10,4) | Percentual de desconto financeiro venda a Prazo. | OPERACIONAL | — |
| TIPODESCONTO | VARCHAR2(1) | Tipo do desconto. | OPERACIONAL | — |
| PERDESCMAX | NUMBER(10,2) | Percentual máximo de desconto. | OPERACIONAL | — |
| CODPLPAGMAX | NUMBER(4,0) | Indica o Plano de Pagamento máximo para desconto por volume. | OPERACIONAL | — |
| CREDITASOBREPTABELA | VARCHAR2(1) | Indica se Credita RCA na venda com preço maior que o preço com desconto por volume automático. | OPERACIONAL | — |
| DATA | DATE | Data de Exclusão do registro da tabela PCDESCQUANT. | OPERACIONAL | — |
| CODDESCONTO | NUMBER(8,0) | Indica o código do desconto. | OPERACIONAL | — |
| CONSIDERACALCGIROMEDIC | VARCHAR2(1) | Considera politica no calculo do giro (medicamentos) | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
