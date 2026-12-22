# 📊 Tabela: PCMOVSERIE

> **Descrição (Oracle):** Tabela que cadastra os números de série para cada um dos produtos contidos nos itens da nota de saída.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSVENDA | NUMBER(10,0) | Indica o numero da transação realizada. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Indica o código do Produto. | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(20,0) | Indica o número de Sequencia dos itens da nota. | CHAVE PRIMÁRIA (PK) | — |
| NUMSERIE | VARCHAR2(20) | Indica o número de série a ser cadastrado. | CHAVE PRIMÁRIA (PK) | — |
| DATACADASTRO | DATE | Indica a data de cadastro da série dos produtos. | OPERACIONAL | — |
| USUARIO | NUMBER(8,0) | Indica o usuário que está realizando a inclusão dos números de série. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
