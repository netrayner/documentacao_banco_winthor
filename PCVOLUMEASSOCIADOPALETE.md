# 📊 Tabela: PCVOLUMEASSOCIADOPALETE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMVOL | VARCHAR2(40) | Número do volume | CHAVE PRIMÁRIA (PK) | — |
| CODPALETE | VARCHAR2(80) | Código do palete | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(10,0) | Número da sequência | OPERACIONAL | — |
| DATA | DATE | Data da inclusão | OPERACIONAL | — |
| CODFUNC | NUMBER(6,0) | Código do funcionário que incluiu | OPERACIONAL | — |
| CODBOX | NUMBER(6,0) | Código do Box | OPERACIONAL | — |
| CODROTA | NUMBER(6,0) | Código da Rota | OPERACIONAL | — |
| DTASSOCIACAOBOX | DATE | Data de associação do box | OPERACIONAL | — |
| CODFUNCASSCBOX | NUMBER(6,0) | Código do funcionário que associou ao box. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
