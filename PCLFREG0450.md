# 📊 Tabela: PCLFREG0450

> **Descrição (Oracle):** Tabela de armazenamento do registro 0450 do livro eletronico

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODREG | NUMBER(6,0) | Indica o código do registro. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Indica o código da Filial. | OPERACIONAL | — |
| MES | NUMBER(2,0) | Indica o mês a ser gerado no arquivo. | OPERACIONAL | — |
| ANO | NUMBER(4,0) | Indica o ano a ser gerado no arquivo. | OPERACIONAL | — |
| TIPOMOV | VARCHAR2(1) | Indica o tipo de movimento. | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Indica o número de carregamento. | OPERACIONAL | — |
| NUMTRANSINI | NUMBER(10,0) | Indica o número de transação inicial. | OPERACIONAL | — |
| NUMTRANSFIM | NUMBER(10,0) | Indica o número de transação final. | OPERACIONAL | — |
| TEXTO | VARCHAR2(4000) | Indica o texto a ser gerado. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
