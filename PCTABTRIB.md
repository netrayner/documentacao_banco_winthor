# 📊 Tabela: PCTABTRIB

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODFILIALNF | VARCHAR2(2) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| UFDESTINO | VARCHAR2(2) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODST | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| DTULTALTER | DATE | Utilizado para permitir carga parcial pela rotina 2001 | OPERACIONAL | — |
| CODTRIBPISCOFINS | NUMBER(4,0) | Código Tributação Pis/Cofins | OPERACIONAL | — |
| IDENTIFICARTRIB | VARCHAR2(200) | Indentificação do arquivo importado | OPERACIONAL | — |
| IDENTIFICARTRIBIPI | VARCHAR2(200) | Código de identificação do IPI | OPERACIONAL | — |
| IDENTIFICARTRIBPISCOFINS | VARCHAR2(200) | Código de identificação do PIS/COFINS | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| CODFILIALINTEGRACAO | NUMBER(3,0) | Código da Filial de Integração | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data alteração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
