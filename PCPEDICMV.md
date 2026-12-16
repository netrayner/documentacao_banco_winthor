# 📊 Tabela: PCPEDICMV

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Número do pedido | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(20,0) | Número de sequência do item dentro do pedido | CHAVE PRIMÁRIA (PK) | — |
| CODFORMULA | VARCHAR2(200) | Código da fórmula utilizado | OPERACIONAL | — |
| CMVFORMULA | CLOB | Fórmula utilizado no cálculo do CMV | OPERACIONAL | — |
| CMVMEMORIA | CLOB | Memória de cálculo do CMV | OPERACIONAL | — |
| CMVVARIAVEIS | CLOB | Variáveis de usado no cálculo do CMV | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
