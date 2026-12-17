# 📊 Tabela: PCCOMISSAORCACLIPROD

> **Descrição (Oracle):** Tabela para armazenar do registro de comissão para RCA por Cliente e Produto.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLI | NUMBER(6,0) | Código do cliente a ser utilizado na aplicação da comissão. \|Campo do tipo numérico, de tamanho 6, sem casas decimais, obrigatória. | CHAVE PRIMÁRIA (PK) | — |
| CODUSUR | NUMBER(4,0) | Código do RCA a ser utilizado na aplicação da comissão. \|Campo do tipo numérico, de tamanho 4, sem casas decimais, obrigatória. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto a ser utilizado para aplicação da comissão do RCA. \|Campo do tipo numérico, de tamanho 6, sem casas decimais, obrigatória. | CHAVE PRIMÁRIA (PK) | — |
| DATAINICIAL | DATE | Data inicial de vigência da comissão do RCA. \|Campo do tipo data, obrigatória. | CHAVE PRIMÁRIA (PK) | — |
| DATAFINAL | DATE | Data final de vigência da comissão do RCA. \|Campo do tipo data, obrigatória. | CHAVE PRIMÁRIA (PK) | — |
| PERCOM | NUMBER(6,2) | Valor do percentual da comissão do RCA. \|Campo do tipo numérico, de tamanho 6, com 2 casas decimais. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
