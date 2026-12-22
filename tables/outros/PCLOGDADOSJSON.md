# 📊 Tabela: PCLOGDADOSJSON

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATAINCLUSAO | DATE | Data hora de inclusão do registro | OPERACIONAL | — |
| NOMETABELA | VARCHAR2(32) | Nome da tabela pertencente ao registro | OPERACIONAL | — |
| TRANSACAO | NUMBER(12,0) | Código identificar do registro na tabela | OPERACIONAL | — |
| OPERACAO | VARCHAR2(1) | Define o tipo de operação do log gerado | OPERACIONAL | — |
| ROTINA | VARCHAR2(64) | Nome do aplicativo que gerou o log | OPERACIONAL | — |
| MAQUINA | VARCHAR2(64) | Nome da estação de trabalho | OPERACIONAL | — |
| OSUSER | VARCHAR2(30) | Nome do usuário logado na estação | OPERACIONAL | — |
| REGISTRO | CLOB | Conteúdo do registro alterado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
