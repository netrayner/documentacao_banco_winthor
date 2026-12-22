# 📊 Tabela: PCSERASA_REGISTRO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Código interno da consulta | CHAVE ESTRANGEIRA (FK) | [PCSERASA_CONSULTAS](../outros/PCSERASA_CONSULTAS.md) |
| TIPO | VARCHAR2(100) | Tipo do layout | OPERACIONAL | — |
| NOME_TIPO | VARCHAR2(100) | Tipo de informação do layout | OPERACIONAL | — |
| SEQ_TIPO | NUMBER(10,0) | Sequencial interno | OPERACIONAL | — |
| NOME_CAMPO | VARCHAR2(400) | Descrição do campo | OPERACIONAL | — |
| SEQ_NOME | VARCHAR2(3) | Sequencial do campo no layout | OPERACIONAL | — |
| VALOR_CAMPO | VARCHAR2(400) | Valor importado | OPERACIONAL | — |
| LINHA | VARCHAR2(6) | Linha do arquivo importada | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
