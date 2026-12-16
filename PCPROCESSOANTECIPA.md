# 📊 Tabela: PCPROCESSOANTECIPA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSVENDA | NUMBER(10,0) | Número de transação de venda vinculado ao titulo a receber que esta sendo processado | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Número da prestação do título a receber que esta sendo processado | OPERACIONAL | — |
| NUMTRANSVENDAORIG | NUMBER(10,0) | Número de transação de venda que originou o processo | OPERACIONAL | — |
| PRESTORIG | VARCHAR2(2) | Número da prestação do título a receber que originou o processo | OPERACIONAL | — |
| DATAPROCESSO | TIMESTAMP(6) | Data e hora que foi realizado o processo | OPERACIONAL | — |
| ROTINA | VARCHAR2(5) | Rotina do WTA que realizou o processo | OPERACIONAL | — |
| STATUS | VARCHAR2(15) | Status do processo Aguardando e Executado | OPERACIONAL | — |
| OPERACAO | VARCHAR2(2) | Código da operação de integração que esta sendo processado | OPERACIONAL | — |
| VALORANTECIPA | NUMBER(12,2) | Valor que foi antecipado | OPERACIONAL | — |
| DATAANTECIPA | DATE | Data e hora que foi antecipado | OPERACIONAL | — |
| IDANTECIPA | VARCHAR2(14) | Identificador do titulo que retornou da API do Antecipa | OPERACIONAL | — |
| PROCESSO | VARCHAR2(15) | Tipo do processamento da integração Manual e Automático | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
