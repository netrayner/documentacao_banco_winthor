# 📊 Tabela: PCFORMULATINTA

> **Descrição (Oracle):** Tabela de Fórmula de Tintas.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMAQUINA | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CHAVEPRINCIPAL | VARCHAR2(40) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODMONTADORA | VARCHAR2(40) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODFORMULA | VARCHAR2(25) | Sem descrição | OPERACIONAL | — |
| CODLINHA | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| CODSIGLAPAIS | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| CODQUALIDADE | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| ALTERNATIVA | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| DESCFORMULA | VARCHAR2(70) | Sem descrição | OPERACIONAL | — |
| ANO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PESOESPECIFICOFORMULA | NUMBER(24,18) | Sem descrição | OPERACIONAL | — |
| CODIGOOEM_FABRICANTE | VARCHAR2(400) | Sem descrição | OPERACIONAL | — |
| CODBASE | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| ANOINICIAL | NUMBER(4,0) | Determina o ano inicial dos carros que a cor da tinta atende. | OPERACIONAL | — |
| ANOFINAL | NUMBER(4,0) | Determina o ano final dos carros que a cor da tinta atende. | OPERACIONAL | — |
| NOMEPRODUTO | VARCHAR2(100) | Identifica o nome do produto do qual a formula de tinta pertence. | OPERACIONAL | — |
| NOMESUBPRODUTO | VARCHAR2(100) | Identifica o nome do subproduto do qual a formula de tinta pertence. | OPERACIONAL | — |
| SITUACAO | VARCHAR2(1) | situação da formula de tinta | CHAVE PRIMÁRIA (PK) | — |
| CODGRUPO | VARCHAR2(10) | CÓD. DO GRUPO DA TINTA | OPERACIONAL | — |
| DTULTALTER | DATE | Data de alteração | OPERACIONAL | — |
| DTIMPORTACAO | DATE | Data de importação | OPERACIONAL | — |
| AUXILIARIMPORTACAO | VARCHAR2(150) | Auxiliar Importação | OPERACIONAL | — |
| OBS | VARCHAR2(200) | OBSERVAÇÃO DA FORMULA DE TINTA | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
