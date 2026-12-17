# 📊 Tabela: PCPRODUTOTINTA

> **Descrição (Oracle):** Tabelas de Produtos do Fabricante de Tintas.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMAQUINA | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODLINHA | VARCHAR2(40) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPRODTINTA | VARCHAR2(40) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODTCOMP | VARCHAR2(2) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DESCPROD | VARCHAR2(70) | Sem descrição | OPERACIONAL | — |
| PESOESPECIFICO | NUMBER(10,6) | Sem descrição | OPERACIONAL | — |
| CAPACIDADEVOLUMELATA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CODPRODWINTHOR | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODBASETIPO | VARCHAR2(10) | CÓD. DO TIPO BASE DA TINTA | OPERACIONAL | — |
| CODAUXILIARTINTA | VARCHAR2(20) | CÓDIGO AUXILIAR DA TINTA | OPERACIONAL | — |
| DESCONSIDERARPIGMENTOS | VARCHAR2(1) | DESCONSIDERAR PREÇO DOS PIGMENTOS | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
