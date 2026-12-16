# 📊 Tabela: PCPARAMETROCONTACONTABIL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGOPARAMETRO | NUMBER(10,0) | Indica o código do parâmetro. | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAOPARAMETRO | VARCHAR2(40) | Indica a descrição do parâmetro. | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Indica a situação do parâmetro - [A]tiva ou [D]esativa. | OPERACIONAL | — |
| SIGLA | VARCHAR2(5) | Sigla do parâmetro contabil | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
