# 📊 Tabela: PCTABTRIBLOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Referente ao código do produto | OPERACIONAL | — |
| CODFILIALNF | VARCHAR2(2) | Referente ao código da filial | OPERACIONAL | — |
| UFDESTINO | VARCHAR2(2) | Referente a UF de destino | OPERACIONAL | — |
| CODST | NUMBER(4,0) | Vinculo com a PCTRIBUT | OPERACIONAL | — |
| DTULTALTER | DATE | Data da alteração do registro | OPERACIONAL | — |
| CODTRIBPISCOFINS | NUMBER(4,0) | Codigo referente a tributacação pis/cofins | OPERACIONAL | — |
| IDENTIFICARTRIB | VARCHAR2(200) | Indentificação do arquivo importado | OPERACIONAL | — |
| USUARIOALTERACAO | VARCHAR2(30) | Usuário do winthor que fez a alteração | OPERACIONAL | — |
| MAQUINA | VARCHAR2(30) | Máquina que a alteração foi realizada | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(60) | Observações gerais da alteração | OPERACIONAL | — |
| IDENTIFICARTRIBIPI | VARCHAR2(200) | Código de identificação do IPI | OPERACIONAL | — |
| IDENTIFICARTRIBPISCOFINS | VARCHAR2(200) | Código de identificação do PIS/COFINS | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
