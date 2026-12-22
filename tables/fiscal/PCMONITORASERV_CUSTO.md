# 📊 Tabela: PCMONITORASERV_CUSTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DTGERACAO | DATE | Data e hora da movimentação | OPERACIONAL | — |
| TRANSACAO | VARCHAR2(15) | Numero da transação de movimentada | OPERACIONAL | — |
| TIPOMOVIMENTACAO | VARCHAR2(1) | Tipo da movimentação | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| CODPROD | NUMBER(10,0) | Código do produto | OPERACIONAL | — |
| NUMSEQ | NUMBER(6,0) | Sequencial do produto | OPERACIONAL | — |
| ROTINA | VARCHAR2(60) | Rotina que chamou o serviço de custo | OPERACIONAL | — |
| CALCULA_GERENCIAL | VARCHAR2(1) | Calcula custo gerencial | OPERACIONAL | — |
| CALCULA_CONTABIL | VARCHAR2(1) | Calcula custo contabil | OPERACIONAL | — |
| INFORMACOES | VARCHAR2(400) | Passos do serviço de custo | OPERACIONAL | — |
| MSG_RETORNO | VARCHAR2(4000) | Mensagens de retorno de erro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
