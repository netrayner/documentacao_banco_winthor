# 📊 Tabela: PCRECARGACEL

> **Descrição (Oracle):** Tabela para armazenar informações de recarga de celular

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data da recarga. | OPERACIONAL | — |
| CODFUNCCX | NUMBER(8,0) | Código Funcionário do Caixa. | OPERACIONAL | — |
| NUMCAIXA | NUMBER(4,0) | Número do Caixa. | CHAVE PRIMÁRIA (PK) | — |
| NUMSERIEEQUIP | VARCHAR2(30) | Número de Série do ECF. | OPERACIONAL | — |
| NUMCUPOM | NUMBER(10,0) | Número do comprovante gerencial de recarga. | OPERACIONAL | — |
| NSU | NUMBER(6,0) | Número Sequencial Único da Transação de Recarga. | OPERACIONAL | — |
| OPERADORA | VARCHAR2(15) | Operadora de Recarga de Celular. | OPERACIONAL | — |
| VALOR | NUMBER(12,2) | Valor da Recarga. | OPERACIONAL | — |
| NUMPEDECF | NUMBER(10,0) | Número do Pedido do Caixa. | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da Transação de Venda. | OPERACIONAL | — |
| EXPORTADO | VARCHAR2(1) | Exportação para Servidor. | OPERACIONAL | — |
| DTEXPORTACAO | DATE | Data de Exportação para o Servidor. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial. | OPERACIONAL | — |
| RECNUM | NUMBER(8,0) | Código de reçacionamento com a tabela PCLANC. | OPERACIONAL | — |
| CODOPERRECARGACEL | NUMBER(14,0) | Filial/Regional da operadora de celular. | OPERACIONAL | — |
| TIPOOPERACAO | VARCHAR2(1) | Tipo de operação | OPERACIONAL | — |
| INFPRODUTO | VARCHAR2(40) | Informação do produto | OPERACIONAL | — |
| NUMFECHAMENTOMOVCX | NUMBER(10,0) | Numero de fechamento | OPERACIONAL | — |
| DTMOVIMENTOCX | DATE | Data de fechamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
