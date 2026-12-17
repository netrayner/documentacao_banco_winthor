# 📊 Tabela: PCCONTROLEDEENTREGA

> **Descrição (Oracle):** Tabela de controle de entregas.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSVENDA | NUMBER(10,0) | Indica o numero de transação de venda. | CHAVE PRIMÁRIA (PK) | — |
| CODPRACADESTINO | NUMBER(6,0) | Indica o código destino da entrega. | OPERACIONAL | — |
| DATAHORA | DATE | Indica o data e hora de geração. | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Indica o código do cliente. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial. | OPERACIONAL | — |
| CODMOTORISTA | NUMBER(8,0) | Indica o código do motorista. | OPERACIONAL | — |
| DATASAIDA | DATE | Indica o data e hora de saída. | OPERACIONAL | — |
| DATARETORNO | DATE | Indica o data e hora de retorno. | OPERACIONAL | — |
| NUMDOC | NUMBER(10,0) | Indica o número do documento. | OPERACIONAL | — |
| VALORDOC | NUMBER(12,2) | Indica o valor do documento. | OPERACIONAL | — |
| VALORFRETE | NUMBER(12,2) | Indica o valor do frete. | OPERACIONAL | — |
| VALORFRETEADICIONAL | NUMBER(12,2) | Indica o valor de frete adicional. | OPERACIONAL | — |
| VALORCOMISSAOFRETE | NUMBER(12,2) | Indica o valor da comissão paga esta entrega. | OPERACIONAL | — |
| OBS | VARCHAR2(200) | Indica a observações. | OPERACIONAL | — |
| DTPAGCOMISSAO | DATE | Indica quando a comissão foi paga para o profissional. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
