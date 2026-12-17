# 📊 Tabela: PCINTEGRACAOPARAMETRO

> **Descrição (Oracle):** Tabela para gravar parâmetros que serão utilizados pela integração.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| SEQPED2562 | NUMBER(6,0) | Indica o número sequencial do pedido a ser exportado. | OPERACIONAL | — |
| FAIXAINIPED2562 | NUMBER(6,0) | Indica o valor inicial do sequencial do pedido a ser exportado. | OPERACIONAL | — |
| FAIXAFIMPED2562 | NUMBER(6,0) | Indica o valor final do squencicial do pedido a ser exportado. | OPERACIONAL | — |
| IDTRANSPED2562 | NUMBER(6,0) | Indica o código da transação de estoque para o pedido de venda. | OPERACIONAL | — |
| SEQNFE2562 | NUMBER(6,0) | Indica o número sequencial da nota fisca de entrada a ser exportado. | OPERACIONAL | — |
| FAIXAININFE2562 | NUMBER(6,0) | Indica o valor inicial do sequencial da noata fiscal de entrada a ser exportado. | OPERACIONAL | — |
| FAIXAFIMNFE2562 | NUMBER(6,0) | Indica o valor final do squencicial da nota fiscal de entrada a ser exportado. | OPERACIONAL | — |
| IDTRANSNFE2562 | NUMBER(6,0) | Indica o código da transação de estoque para nota fiscal de entrada. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial. | OPERACIONAL | — |
| DIRENT | VARCHAR2(100) | Diretório dos arquivo de entreda onde os arquivos serão gerados. | OPERACIONAL | — |
| DIRENTBKP | VARCHAR2(100) | Diretório de backup dos arquivo de entreda. | OPERACIONAL | — |
| DIRSAI | VARCHAR2(100) | Diretório dos arquivo de saída. | OPERACIONAL | — |
| DIRSAIBKP | VARCHAR2(100) | Diretório de backup dos arquivo de saída. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
