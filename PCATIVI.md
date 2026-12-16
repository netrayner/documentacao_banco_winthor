# 📊 Tabela: PCATIVI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODATIV | NUMBER(6,0) | Código atividade. | CHAVE PRIMÁRIA (PK) | — |
| RAMO | VARCHAR2(40) | Ramo. | OPERACIONAL | — |
| PERCDESC | NUMBER(5,2) | Percentual de desconto. | OPERACIONAL | — |
| CODCP | VARCHAR2(6) | Código CP. | OPERACIONAL | — |
| CODCATEGORIAKRAFT | NUMBER(2,0) | Código categoria KRAFT. | OPERACIONAL | — |
| CODRAMONESTLE | NUMBER(6,0) | Código ramo Nestle. | OPERACIONAL | — |
| CODCATEGORIABAUDU | VARCHAR2(10) | Código Categoria BAUDU. | OPERACIONAL | — |
| ATACADISTA | VARCHAR2(1) | Campo para identificação se o ramo de atividade é atacadista ou não. | OPERACIONAL | — |
| COR | VARCHAR2(30) | Cor. | OPERACIONAL | — |
| CODATIVPRINC | NUMBER(6,0) | Indica o código do ramo de atividade principal.. | OPERACIONAL | — |
| PERCREDALIQIPI | NUMBER(18,6) | Percentual de Redução da Alíquota de IPI | OPERACIONAL | — |
| CALCULAST | VARCHAR2(1) | Define se irá calcular ST ou não para o ramo de atividade | OPERACIONAL | — |
| CATVAREJODORI | VARCHAR2(5) | Categoria do varejo para integração com DORI | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| DATAALTERACAO | DATE | Indica a última vez que a tabela foi modificada | OPERACIONAL | — |
| DATACADASTRO | DATE | Indica a data de cadastro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
