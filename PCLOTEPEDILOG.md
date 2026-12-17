# 📊 Tabela: PCLOTEPEDILOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Número do pedido de venda | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | código do produto | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | número da sequência do produto no pedido | OPERACIONAL | — |
| DATA | DATE | Data e hora da gravação do log | OPERACIONAL | — |
| POSICAO | VARCHAR2(1) | Posição do pedido | OPERACIONAL | — |
| QT | NUMBER(22,6) | Quantidade atual | OPERACIONAL | — |
| QT_ANT | NUMBER(22,6) | Quantidade anterior | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(30) | Número do lote atual | OPERACIONAL | — |
| NUMLOTE_ANT | VARCHAR2(30) | Número do lote anterior | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(80) | Programa que realizou a ação | OPERACIONAL | — |
| USUARIO | VARCHAR2(80) | Usuário do sistema operacional | OPERACIONAL | — |
| MAQUINA | VARCHAR2(80) | Máquina que realizou a ação | OPERACIONAL | — |
| OBSAPLICACAO | VARCHAR2(200) | Observação da aplicação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
