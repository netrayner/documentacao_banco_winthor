# 📊 Tabela: PCARQUIVOCONTABIL

> **Descrição (Oracle):** Tabela de histórico de geração de arquivos contábeis.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODARQCONT | NUMBER(10,0) | Indica código de controle do arquivo. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Cód. Da filial. | CHAVE PRIMÁRIA (PK) | — |
| DTGERACAO | DATE | Data da geracao do arquivo. | OPERACIONAL | — |
| PERINI | DATE | Periodo inicial que foi escolhido para geração do arquivo. | OPERACIONAL | — |
| PERFIM | DATE | Periodo final que foi escolhido para geração do arquivo. | OPERACIONAL | — |
| REGISTRO | CLOB | Arquivo gerado. | OPERACIONAL | — |
| TIPOARQ | VARCHAR2(1) | Tipo do Arquivo. | OPERACIONAL | — |
| ROTINA | VARCHAR2(40) | Rotina do Winthor que foi gerado o arquivo. | OPERACIONAL | — |
| VERSAO | VARCHAR2(20) | Qual a versão da rotina que gerou o arquivo. | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(300) | Nome do arquivo gerado. | OPERACIONAL | — |
| HORAGERACAO | VARCHAR2(10) | Horário em que foi gerado o arquivo. | OPERACIONAL | — |
| TIPOESCRITURACAO | VARCHAR2(1) | Indica qual a forma de escrituração foi gerada. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
