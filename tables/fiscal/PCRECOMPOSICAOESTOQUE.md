# 📊 Tabela: PCRECOMPOSICAOESTOQUE

> **Descrição (Oracle):** Parâmetros para recomposição automatica de estoques

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da Filial | CHAVE PRIMÁRIA (PK) | — |
| TIPOEVENTO | VARCHAR2(2) | Tipo de Evento que definirá os dias que serão utilizados para calcular o estoque mínimo ou máximo de um produto. (SB)Sub-Categoria, (CA)Categoria, (SE)Seção, (DE)Departamento, (SC)Sub-Classe ou (C)Classe. | CHAVE PRIMÁRIA (PK) | — |
| CODEVENTO | VARCHAR2(6) | Código referente ao tipo de evento | CHAVE PRIMÁRIA (PK) | — |
| DIASESTOQUEMIN | NUMBER(3,0) | Dias para calcular o estoque mínimo que a empresa deverá manter do produto | OPERACIONAL | — |
| DIASESTOQUEMAX | NUMBER(3,0) | Dias para calcular o estoque máximo que a empresa deverá manter do produto | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
