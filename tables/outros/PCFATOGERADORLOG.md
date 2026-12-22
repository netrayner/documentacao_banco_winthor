# 📊 Tabela: PCFATOGERADORLOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDFATOGERADOR | NUMBER(10,0) | Número sequencial único usado como chave primária | CHAVE PRIMÁRIA (PK) | — |
| CODFATOGERADOR | NUMBER(8,0) | Indica o código do fato gerador | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(60) | Indica o descrição do fato gerador | OPERACIONAL | — |
| SQLFATOGERADOR | CLOB | Indica o SQL do fato gerador responsável pela regra contábil | OPERACIONAL | — |
| TIPOLANCAMENTO | VARCHAR2(2) | Indica o tipo do fato gerador da movimentação | OPERACIONAL | — |
| OBSERVACAO | CLOB | Indica a observação do fato gerador. | OPERACIONAL | — |
| DATALOG | DATE | Indica a data da inserção do registro na tabela. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
