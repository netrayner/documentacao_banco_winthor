# 📊 Tabela: PCEXCECAOCADASTROSFISCAIS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODEXCECAO | NUMBER(6,0) | Código identificador do registro(sequence) | CHAVE PRIMÁRIA (PK) | — |
| TIPO1 | VARCHAR2(2) | Identificador do primeiro tipo de exceção(pode ser um ou um conjunto de caracteres, que a rotina que fizer o uso deste registro entenda seu significado) | OPERACIONAL | — |
| VALOR1 | VARCHAR2(10) | Valor da primeira exceção | OPERACIONAL | — |
| TIPO2 | VARCHAR2(2) | Identificador do segundo tipo de exceção(pode ser um ou um conjunto de caracteres, que a rotina que fizer o uso deste registro entenda seu significado) | OPERACIONAL | — |
| VALOR2 | VARCHAR2(10) | Valor da segunda exceção | OPERACIONAL | — |
| TIPO3 | VARCHAR2(2) | Identificador do terceiro tipo de exceção(pode ser um ou um conjunto de caracteres, que a rotina que fizer o uso deste registro entenda seu significado) | OPERACIONAL | — |
| VALOR3 | VARCHAR2(10) | Valor da terceira exceção | OPERACIONAL | — |
| TIPO4 | VARCHAR2(2) | Identificador do quarto tipo de exceção(pode ser um ou um conjunto de caracteres, que a rotina que fizer o uso deste registro entenda seu significado) | OPERACIONAL | — |
| VALOR4 | VARCHAR2(10) | Valor da quarta exceção | OPERACIONAL | — |
| CODCADASTROPRINC | VARCHAR2(10) | Código do cadastro principal que possui exceção | OPERACIONAL | — |
| CODCADASTROEXCECAO | VARCHAR2(10) | Código de exceção do cadastro, que será utilizado caso atenda as regras da exceção principal | OPERACIONAL | — |
| ROTINA | VARCHAR2(20) | Rotina que pertence os registros da tabela | OPERACIONAL | — |
| CODBENEFICIOFISCALCOMPLE | VARCHAR2(100) | Código de beneficio fiscal complementar | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data de alteração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
