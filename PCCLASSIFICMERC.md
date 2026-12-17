# 📊 Tabela: PCCLASSIFICMERC

> **Descrição (Oracle):** Tabela armazena as inform. necessarias para calcular o preço sugerido.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLASSIFICMERC | NUMBER(6,0) | Chave primaria para a tabela. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Representa para qual filial sera válido a regra. | OPERACIONAL | — |
| CODDEPTO | NUMBER(6,0) | Departamento vinculado a classificacao. | OPERACIONAL | — |
| CODSEC | NUMBER(6,0) | Seção vinculada a classificacao. | OPERACIONAL | — |
| CODCATEGORIA | NUMBER(6,0) | Categoria vinculada a classificacao. | OPERACIONAL | — |
| CODSUBCATEGORIA | NUMBER(6,0) | Sub Categoria vinculada a classificacao. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Produto vinculado a classificacao. | OPERACIONAL | — |
| MARGEMVAREJO | NUMBER(6,2) | Margem para sugerir preço de varejo. | OPERACIONAL | — |
| MARGEMATAC | NUMBER(6,2) | Margem para sugerir preço de atacado. | OPERACIONAL | — |
| MARGEMMINVAREJO | NUMBER(6,2) | Margem minima para sugerir preco varejo. | OPERACIONAL | — |
| MARGEMMINATAC | NUMBER(6,2) | Margem minima para sugerir preco de atacado. | OPERACIONAL | — |
| CODST | NUMBER(4,0) | Codigo da Situacao tributaria. | OPERACIONAL | — |
| CODCOMPRADOR | NUMBER(8,0) | Código do comprador | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
