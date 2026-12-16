# 📊 Tabela: PCSYSTAXLOGALT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data e hora da inclusão do log. | OPERACIONAL | — |
| ID | NUMBER(20,0) | Identificação do registro | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do Produto | OPERACIONAL | — |
| CODFIGURA | NUMBER(8,0) | Código da Figura de tributação | OPERACIONAL | — |
| ORIGEM | VARCHAR2(30) | Identificação da origem do log registrado | OPERACIONAL | — |
| CODCENARIO | VARCHAR2(12) | Código do cenário da tributação Systax | OPERACIONAL | — |
| NCM | VARCHAR2(15) | Código do Ncm | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Situação tributária | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(3) | Código da filial geradora do log | OPERACIONAL | — |
| PERCICMRED | NUMBER(12,4) | Percentual de redução do Icms | OPERACIONAL | — |
| PERCICMSDIFERIDO | NUMBER(18,4) | Percentual diferido do icms | OPERACIONAL | — |
| PERICM | NUMBER(18,4) | Percentual do icms | OPERACIONAL | — |
| PERCICMSDESONERACAO | NUMBER(18,4) | Percentual icms desoneração | OPERACIONAL | — |
| PERCFUNCEP | NUMBER(18,4) | Percentual funcep | OPERACIONAL | — |
| VLPAUTAICMS | NUMBER(18,4) | Valor Pauta ICMS | OPERACIONAL | — |
| PERCDIFALIQUOTAS | NUMBER(18,4) | Percentual Diferencial de aliquota | OPERACIONAL | — |
| REDBASEIVA | NUMBER(18,4) | Redução base Iva | OPERACIONAL | — |
| PERCALIQINT | NUMBER(18,4) | Percentual aliquota interna | OPERACIONAL | — |
| PERCFECP | NUMBER(18,4) | Percentual Fecp | OPERACIONAL | — |
| PERCMVAORIG | NUMBER(18,4) | Percentual Mva Orig | OPERACIONAL | — |
| PERCIVA | NUMBER(18,4) | Percentual Iva | OPERACIONAL | — |
| VLPAUTA | NUMBER(18,4) | Valor Pauta | OPERACIONAL | — |
| PERCIVAICMANTECIP | NUMBER(18,4) | Percentual Iva Icm Antecipado | OPERACIONAL | — |
| VLPAUTAICMSANTEC | NUMBER(18,4) | Valor pauta icms antecipado | OPERACIONAL | — |
| PERICMSANTECIPADO | NUMBER(18,4) | Percentual icms antecipado | OPERACIONAL | — |
| PISCOFINSRETIDO | VARCHAR2(1) | Identificador do produto é retido ou não para o processo do PisCofins | OPERACIONAL | — |
| CODSITTRIBPISCOFINS | NUMBER(3,0) | Código da situação tributária do pis e cofins. Cst | OPERACIONAL | — |
| PERPIS | NUMBER(12,4) | Percentual do pis | OPERACIONAL | — |
| PERCOFINS | NUMBER(12,4) | Percentual do Cofins | OPERACIONAL | — |
| EXTIPI | VARCHAR2(6) | Registro do Ipi | OPERACIONAL | — |
| PERCIPI | NUMBER(12,4) | Percentual do IPI | OPERACIONAL | — |
| VLPAUTAIPI | NUMBER(18,4) | Valor da Pauta IPI | OPERACIONAL | — |
| CALCCREDIPI | VARCHAR2(1) | Calcula crédito IPI | OPERACIONAL | — |
| IDTRANS | NUMBER(10,0) | Identificação da transação do log registrado | OPERACIONAL | — |
| MATRICULA | NUMBER(8,0) | Identificação da matricula registrada no Log | OPERACIONAL | — |
| MAQUINA | VARCHAR2(64) | Identificação da máquina utilizada no processo de atualização | OPERACIONAL | — |
| USUARIO | VARCHAR2(64) | Identificação do usuário do banco. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
