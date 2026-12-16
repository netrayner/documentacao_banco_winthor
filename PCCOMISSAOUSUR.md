# 📊 Tabela: PCCOMISSAOUSUR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODUSUR | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PERCDESCINI | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCDESCFIM | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCOM | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| CODFAIXA | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| TIPOCOMISSAO | VARCHAR2(1) | Indica o tipo da comissão: D de Desconto ou V de Valor. | OPERACIONAL | — |
| TIPO | VARCHAR2(2) | Indica o tipo da comissão por RCA: R-RCA, RD-RCA/Depto, RS-RCA/Seção, RP-RCA/Produto. | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | Indica o código do departamento. | OPERACIONAL | — |
| CODSEC | NUMBER(6,0) | Indica o código da seção. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Indica o código do produto. | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
