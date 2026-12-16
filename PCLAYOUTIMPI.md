# 📊 Tabela: PCLAYOUTIMPI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODLAYOUTIMP | NUMBER(10,0) | Campo para identificar os layouts. | OPERACIONAL | — |
| ORDEM | NUMBER(6,0) | Campo para armazenar a ordem da string a ser importada. | OPERACIONAL | — |
| TAMANHO | NUMBER(6,0) | Campo para armazenar o tamanho da string a ser importada. | OPERACIONAL | — |
| TABELA | VARCHAR2(40) | Campo para armazenar o nome da tabela a ser utilizada. | OPERACIONAL | — |
| CAMPO | VARCHAR2(40) | Campo para armazenar o nome do campo a ser utilizado. | OPERACIONAL | — |
| IDENTIFICADORSECAO | VARCHAR2(5) | Campo para armazenar o separador a ser utilizado na importação. | OPERACIONAL | — |
| MASCARALEITURA | VARCHAR2(500) | Campo para máscara a ser utilizada na leitura do campo. | OPERACIONAL | — |
| TIPOVALOR | VARCHAR2(1) | Campo para indicar o tipo do valor. D-Data, T-Texto e N-Número. | OPERACIONAL | — |
| CRITERIO | CLOB | Campo para armazenar a expressão para ser utilizada como critério de importação do registro. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
