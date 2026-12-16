# 📊 Tabela: PCCESTEXCECAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCESTEXCEXAO | NUMBER(6,0) | Código identificador do registro | CHAVE PRIMÁRIA (PK) | — |
| CODSEQCEST | NUMBER(6,0) | Código do cadastro do CEST | CHAVE ESTRANGEIRA (FK) | [PCCEST](PCCEST.md) |
| TIPO1 | VARCHAR2(2) | 1º tipo de exceção do CEST | OPERACIONAL | — |
| VALOR1 | VARCHAR2(10) | 1º valor da exceção do CEST | OPERACIONAL | — |
| TIPO2 | VARCHAR2(2) | 2º tipo de exceção do CEST | OPERACIONAL | — |
| VALOR2 | VARCHAR2(10) | 2º valor da exceção do CEST | OPERACIONAL | — |
| TIPO3 | VARCHAR2(2) | 3º tipo de exceção do CEST | OPERACIONAL | — |
| VALOR3 | VARCHAR2(10) | 3º valor da exceção do CEST | OPERACIONAL | — |
| CODSEQCESTNOVO | NUMBER(6,0) | Código de  exceção do cadastro do CEST | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
