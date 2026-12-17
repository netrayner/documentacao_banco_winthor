# 📊 Tabela: PCAPURACAOFISCALENTRADA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODREGISTRO | NUMBER(10,0) | Código sequencial do registro | CHAVE PRIMÁRIA (PK) | — |
| CODFILIALNF | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número de transação da entrada | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da nota | OPERACIONAL | — |
| MODELO | VARCHAR2(2) | Modelo do documento fiscal | OPERACIONAL | — |
| ESPECIE | VARCHAR2(2) | Espécie do documento fiscal | OPERACIONAL | — |
| CHAVEACESSO | VARCHAR2(44) | Chave de acesso do documento fiscal | OPERACIONAL | — |
| DTENT | DATE | Data de entrada do documento fiscal | OPERACIONAL | — |
| CST | VARCHAR2(3) | Código de Situação Tributária | OPERACIONAL | — |
| CCLASSTRIB | VARCHAR2(6) | Classificação Tributária | OPERACIONAL | — |
| VLCONTABIL | NUMBER(15,2) | Valor Contábil | OPERACIONAL | — |
| VLBASEIBSCBS | NUMBER(15,2) | Valor Base de IBS/CBS | OPERACIONAL | — |
| ALIQCBS | NUMBER(7,4) | Alíquota de CBS | OPERACIONAL | — |
| VLCBS | NUMBER(15,2) | Valor do CBS | OPERACIONAL | — |
| ALIQIBSUF | NUMBER(7,4) | Alíquota do IBS UF | OPERACIONAL | — |
| VLIBSUF | NUMBER(15,2) | Valor do IBS UF | OPERACIONAL | — |
| ALIQIBSMUN | NUMBER(7,4) | Aliquota de IBS Municipal | OPERACIONAL | — |
| VLIBSMUN | NUMBER(15,2) | Valor IBS Municipal | OPERACIONAL | — |
| ALIQIS | NUMBER(7,4) | Alíquota do IS | OPERACIONAL | — |
| VLIS | NUMBER(15,2) | Valor do IS | OPERACIONAL | — |
| VLBASEIS | NUMBER(15,2) | Valor Base do IS | OPERACIONAL | — |
| NUMSQL | VARCHAR2(2) | Número do SQL de origem | OPERACIONAL | — |
| CODOPER | VARCHAR2(2) | Código da Operação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
