# 📊 Tabela: PCEXECUCAOTECHFIN

> **Descrição (Oracle):** Tabela PCEXECUCAOTECHFIN

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| PEDIDO | NUMBER(10,0) | Numero do pedido | OPERACIONAL | — |
| REENVIO | VARCHAR2(1) | Informa se houve reenvio do pedido ou nota | OPERACIONAL | — |
| INTEGRACAO | VARCHAR2(30) | Nome da integração que esta sendo processada | OPERACIONAL | — |
| OPERACAO | VARCHAR2(2) | Armazenar o código da operação de integração da API | OPERACIONAL | — |
| FILIAL | VARCHAR2(2) | Armazena o código da filial | OPERACIONAL | — |
| EXECUCAO | VARCHAR2(1) | Valor M - Manual e A - automático | OPERACIONAL | — |
| DTEXECUCAO | TIMESTAMP(6) | Data e hora em que foi realizada a execução | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Apresentar o status final do processamento da API. S - Sucesso F - Falha ou P-Processando | OPERACIONAL | — |
| DETALHE | CLOB | Apresentar as informações de processamento da API e retorno por ela apresentada | OPERACIONAL | — |
| NOTAFISCAL | NUMBER(10,0) | Número da nota fiscal que esta sendo processado | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação de saída do título que esta sendo processado | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Número da prestação do título que esta sendo processado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
