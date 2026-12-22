# 📊 Tabela: PCLOGAPIASD

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data do log | OPERACIONAL | — |
| VERSAO | VARCHAR2(100) | Versão da API | OPERACIONAL | — |
| ARTEFATO | VARCHAR2(400) | Nome do Artefato | OPERACIONAL | — |
| METODO | VARCHAR2(200) | Método executado | OPERACIONAL | — |
| PARAMETROS_URL | VARCHAR2(1000) | Parâmetros recebidos pela URL | OPERACIONAL | — |
| PARAMETROS_CORPO | VARCHAR2(1000) | Parâmetros recebidos no Corpo | OPERACIONAL | — |
| SITUACAO | VARCHAR2(100) | Situação de processamento | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(1000) | Descrição | OPERACIONAL | — |
| TIPOLOG | VARCHAR2(1) | Tipo de Log (I, E) | OPERACIONAL | — |
| TIPOIDENTIFICADOR | VARCHAR2(100) | Tipo de identifcação. Ex: PCNFSAID.NUMTRANSVENDA | OPERACIONAL | — |
| IDENTIFICADOR | NUMBER(22,0) | Número do Identificador. Ex: 1000000 | OPERACIONAL | — |
| SEQUENCIA | NUMBER(22,0) | Número Sequencial | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
