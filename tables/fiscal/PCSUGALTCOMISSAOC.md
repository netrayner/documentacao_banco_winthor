# 📊 Tabela: PCSUGALTCOMISSAOC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODALTERACAO | NUMBER(10,0) | Indica o código da alteração de sugestão gerada. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial para a sugestão de alteração para comissão. | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Indica o número da transação de venda da nota fiscal da sugestão de alteração para comissão. | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Indica o código do RCA da nota fiscal da sugestão de alteração para comissão. | OPERACIONAL | — |
| CODMOTORISTA | NUMBER(8,0) | Indica o código do motorista do carregamento da nota fiscal da sugestão de alteração para comissão. | OPERACIONAL | — |
| VLTOTALNF | NUMBER(18,6) | Indica o valor total da nota fiscal da sugestão de alteração para comissão. | OPERACIONAL | — |
| PERCLUCRO | NUMBER(8,4) | Indica o percentual de lucro da nota fiscal da sugestão de alteração para comissão. | OPERACIONAL | — |
| VALORDIFMOT | NUMBER(18,6) | Indica o valor da diferença após a alteração do percentual de comissão do motorista. | OPERACIONAL | — |
| VALORDIFRCA | NUMBER(18,6) | Indica o valor da diferença após a alteração do percentual de comissão para RCA. | OPERACIONAL | — |
| SITUACAO | VARCHAR2(1) | Indica a situação da sugestão valores possíveis [P] Pendente, [R] Rejeitada e [A] Aprovada | OPERACIONAL | — |
| DTFECHA | DATE | Indica a data de fechamento da sugestão. | OPERACIONAL | — |
| DATA | DATE | Indica a data de geração da sugestão. | OPERACIONAL | — |
| CODFUNCFECHA | NUMBER(8,0) | Indica o código do usuário responsável por realizar o fechamento da sugestão. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
