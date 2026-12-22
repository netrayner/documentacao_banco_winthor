# 📊 Tabela: PCCLIDEPOSITOI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLI | NUMBER(6,0) | Código do Cliente. | OPERACIONAL | — |
| CODBANCO | NUMBER(4,0) | Código do Banco. | OPERACIONAL | — |
| NUMREMESSA | NUMBER(10,0) | Numero Sequencial do Arquivo Gerado. | OPERACIONAL | — |
| DTGERACAO | DATE | Data de Geração do Arquivo. | OPERACIONAL | — |
| TIPOARQ | VARCHAR2(1) | Tipo do Arquivo Gerado. | OPERACIONAL | — |
| NOMEARQUIVO | VARCHAR2(60) | Nome do Arquivo Gerado. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Filial do Arquivo Gerado. | OPERACIONAL | — |
| CODFUNCGER | NUMBER(8,0) | Usuário do Sistema que Gero o Arquivo. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
