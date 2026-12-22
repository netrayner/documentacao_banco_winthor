# 📊 Tabela: PCMETAGARCOM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| MATRICULA | NUMBER(8,0) | Matricula do garçom | CHAVE PRIMÁRIA (PK) | [PCEMPR](../core/PCEMPR.md) |
| DATA | DATE | Data da movimentação | CHAVE PRIMÁRIA (PK) | — |
| VLVENDAPREV | NUMBER(22,6) | Valor da venda prevista / meta | OPERACIONAL | — |
| VLVENDA | NUMBER(22,6) | Valor de venda realizada | OPERACIONAL | — |
| VLDEVOLUCAO | NUMBER(22,6) | Valor da devolução | OPERACIONAL | — |
| VLVENDALIQUIDA | NUMBER(22,6) | Valor de venda líquida | OPERACIONAL | — |
| PRCVENDAATINGIDO | NUMBER(18,6) | Percentual da venda atigindo sobre a meta | OPERACIONAL | — |
| QTCLIENTEPREV | NUMBER(10,0) | Quantidade de cliente prevista / meta | OPERACIONAL | — |
| QTCLIENTE | NUMBER(10,0) | Quantidade de cliente realizado | OPERACIONAL | — |
| PRCCLIENTEATINGIDO | NUMBER(18,6) | Percentual de cliente atigido sobre a meta | OPERACIONAL | — |
| QTMIXPREV | NUMBER(10,0) | Quatnidade de mix de produto mix / meta | OPERACIONAL | — |
| QTMIX | NUMBER(10,0) | Quantidade de miex de produto realizado | OPERACIONAL | — |
| PRCMIXATINGIDO | NUMBER(18,6) | Percentual de mix de produto sobre a meta | OPERACIONAL | — |
| VLTAXASERVICO | NUMBER(22,6) | Valor da taxa do serviço | OPERACIONAL | — |
| PERCCOMISSAOGARCOMGERAL | NUMBER(18,6) | Percentual de comissão do garçom geral | OPERACIONAL | — |
| VLTAXASERVICOCOMISSAO | NUMBER(22,6) | Valor de comissão geral | OPERACIONAL | — |
| PERCCOMISSAOGARCOMCASA | NUMBER(18,6) | Percentual de comissão do garçom pela casa | OPERACIONAL | — |
| VLTAXASERVICOCASA | NUMBER(22,6) | Valor da comissão casa | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| DTALTERADO | DATE | Data de alteração | OPERACIONAL | — |
| CODUSUARIOINC | NUMBER(8,0) | Código do usuário de inclusão | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código de usuário de alteração | OPERACIONAL | — |
| DTAPURACAO | DATE | Data de apuração | OPERACIONAL | — |
| CODUSUARIOAPU | NUMBER(8,0) | Código do usuário que fez a apuração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
