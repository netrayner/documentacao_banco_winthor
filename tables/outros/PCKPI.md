# 📊 Tabela: PCKPI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGOKPI | NUMBER(20,0) | Código do KPI | CHAVE PRIMÁRIA (PK) | — |
| NOME | VARCHAR2(30) | Nome do KPI | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(255) | Detalhamento do KPI | OPERACIONAL | — |
| TAG | VARCHAR2(15) | Label Decorativa do KPI | OPERACIONAL | — |
| TIPO | VARCHAR2(15) | Tipo do KPI | OPERACIONAL | — |
| TAMANHO | VARCHAR2(15) | Tamanho do KPI | OPERACIONAL | — |
| ARQUIVOSQL | CLOB | Select a ser executado | OPERACIONAL | — |
| VALORMAXIMO | NUMBER(16,2) | Valor máximo da escala | OPERACIONAL | — |
| VALORMINIMO | NUMBER(16,2) | Valor minimo da escala | OPERACIONAL | — |
| AREANEGOCIO | VARCHAR2(25) | Area de negocio | OPERACIONAL | — |
| PREFIXO | VARCHAR2(2) | Prefixo númerico | OPERACIONAL | — |
| SUFIXO | VARCHAR2(2) | Sufixo numerico | OPERACIONAL | — |
| INVERTERESCALA | CHAR(1) | Inverter escala | OPERACIONAL | — |
| ESTADO | VARCHAR2(60) | Estado da ultima consolidação | OPERACIONAL | — |
| QTDECASASDECIMAIS | NUMBER(1,0) | Quantidade de casas decimais | OPERACIONAL | — |
| EDITAVEL | CHAR(1) | Permissão para editar | OPERACIONAL | — |
| AGENDAMENTO | CLOB | Agendamento consolidação KPI | OPERACIONAL | — |
| ATIVO | CHAR(1) | KPI Ativo ou Inativo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
