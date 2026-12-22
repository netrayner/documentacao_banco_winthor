# 📊 Tabela: PCLAYOUTBAIXACRED

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(8,0) | Código do layout | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(150) | Descrição do layout | OPERACIONAL | — |
| VERSAO | VARCHAR2(25) | Versão do arquivo | OPERACIONAL | — |
| TIPODADO | VARCHAR2(1) | Define o tipo de dados CSV ou TXT | OPERACIONAL | — |
| DELIMITADOR | VARCHAR2(1) | Caracter delimitador | OPERACIONAL | — |
| MARGEM | NUMBER(4,2) | Campo indica o valor aceito na diferença durante a baixa automatica | OPERACIONAL | — |
| LAYOUTPROPRIO | VARCHAR2(1) | Indica se o layout é próprio | OPERACIONAL | — |
| USANUMCUPOM | VARCHAR2(1) | Usa o número do cupom | OPERACIONAL | — |
| USACODLOJASITEF | VARCHAR2(1) | Usa o CodLojaSitef cadastrado para identificar a filial do Título. | OPERACIONAL | — |
| MARGEMDATA | NUMBER(2,0) | Valor de dias de margem para vinculo entre registro de arquivo de retorno e título do sistema. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
