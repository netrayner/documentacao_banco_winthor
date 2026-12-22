# 📊 Tabela: PCREGRAINTEGRACAOCTB

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODREGRA | NUMBER(38,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| TIPOOPERACAO | CHAR(2) | Sem descrição | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(200) | Sem descrição | OPERACIONAL | — |
| CODPLANOCONTA | NUMBER(5,0) | Sem descrição | OPERACIONAL | — |
| CODREDUZIDO_DB | VARCHAR2(12) | Sem descrição | OPERACIONAL | — |
| CODREDUZIDO_CR | VARCHAR2(12) | Sem descrição | OPERACIONAL | — |
| CODHISTORICO | NUMBER(3,0) | Sem descrição | OPERACIONAL | — |
| HISTORICO_COMPL | VARCHAR2(200) | Sem descrição | OPERACIONAL | — |
| SCRIPTSQL | VARCHAR2(4000) | Sem descrição | OPERACIONAL | — |
| TIPOINTEGRACAO | VARCHAR2(2) | Identifica o tipo da integração: Analítica ou Sintética. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial. | OPERACIONAL | — |
| REGRAATIVA | VARCHAR2(1) | Regra está ativa para integração. | OPERACIONAL | — |
| DESTINORATEIOCC | VARCHAR2(1) | Integração e destino do rateio do centro de custo. 'D'=Integrar na conta débito; 'C'=Integrar na conta débito; 'N'=Não integrar o centro de custo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
