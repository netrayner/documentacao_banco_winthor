# 📊 Tabela: PCLOGCOBMAG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSUBOCORRENCIA | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| CODOCORRENCIA | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODBANCO | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| VLCUSTAS | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| VLDESPESAS | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| CODFILIALCM | VARCHAR2(2) | Novo campo para código da filial, criado para substituir campo de filial já existente (CODFILIAL). | OPERACIONAL | — |
| DTGERACAO | DATE | Data Geração Arquivo de Retorno | OPERACIONAL | — |
| NOSSONUMBCO | VARCHAR2(30) | Nosso Numero do Registro Processado na Baixa | OPERACIONAL | — |
| ARQRETORNO | VARCHAR2(300) | Conteúdo do caminho e nome do arquivo de baixa. | OPERACIONAL | — |
| USUARIO | VARCHAR2(50) | Usuario do windows que processou a baixa do arquivo | OPERACIONAL | — |
| MAQUINA | VARCHAR2(50) | Nome da maquina que processou a baixa do arquivo | OPERACIONAL | — |
| ROTINALANC | NUMBER(4,0) | Código da rotina onde foi processada a baixa do aqrquivo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
