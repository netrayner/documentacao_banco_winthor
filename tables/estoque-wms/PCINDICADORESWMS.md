# 📊 Tabela: PCINDICADORESWMS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DESCRICAO | VARCHAR2(100) | Descrição do indicador | OPERACIONAL | — |
| RUIM | NUMBER(30,0) | Qtde. ruim | OPERACIONAL | — |
| RAZOAVEL | NUMBER(30,0) | Qtde. razoavel | OPERACIONAL | — |
| BOM | NUMBER(30,0) | Qtde. bom | OPERACIONAL | — |
| OTIMO | NUMBER(30,0) | Qtde. otimo | OPERACIONAL | — |
| HABILITACOCKPIT | VARCHAR2(1) | Habilita cockpit | OPERACIONAL | — |
| NUMINVENT | VARCHAR2(4000) | Número do inventário | OPERACIONAL | — |
| TIPOINVENT | VARCHAR2(1) | Tipo do Inventário | OPERACIONAL | — |
| TIPODADOS | VARCHAR2(100) | Tipo dados | OPERACIONAL | — |
| NOMECOMPONENTE | VARCHAR2(100) | Nome do componente | OPERACIONAL | — |
| META | NUMBER(30,0) | Meta | OPERACIONAL | — |
| ORDENACAO | VARCHAR2(1) | Ordernação | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Código do funcionário | OPERACIONAL | — |
| PERIODO | VARCHAR2(4000) | Período | OPERACIONAL | — |
| FILIAL | VARCHAR2(3) | Filial do Indicador | OPERACIONAL | — |
| FORNECEDOR | VARCHAR2(4000) | Fornecedor | OPERACIONAL | — |
| PARAMETROS | VARCHAR2(4000) | parametros | OPERACIONAL | — |
| VALPARAMETROS | VARCHAR2(4000) | valor parametros | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
