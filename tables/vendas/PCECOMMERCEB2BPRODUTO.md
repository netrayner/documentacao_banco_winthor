# 📊 Tabela: PCECOMMERCEB2BPRODUTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial da integração B2B | CHAVE PRIMÁRIA (PK) | — |
| TIPOINTEGRACAO | NUMBER(4,0) | Tipo de integração do B2B | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | — |
| CODAUXILIAR | VARCHAR2(18) | Código de barras formatado com código EAN e fator de conversão, separados pela letra C. | OPERACIONAL | — |
| TIPOCONVERSAO | VARCHAR2(20) | Tipo de conversão (UNIDADE, MASTER, EMBALAGEM ou ALIENACAO) | CHAVE PRIMÁRIA (PK) | — |
| FATORCONVERSAO | NUMBER(18,6) | Fator de conversão para o envio de estoque para o B2B | CHAVE PRIMÁRIA (PK) | — |
| DTINCLUSAO | DATE | Data de inclusão do registro. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
