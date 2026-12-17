# 📊 Tabela: PCCOMISSAOREGIAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFAIXA | NUMBER(8,0) | Código | CHAVE PRIMÁRIA (PK) | — |
| NUMREGIAO | NUMBER(4,0) | Número da região | OPERACIONAL | — |
| PERDESCINI | NUMBER(12,6) | % desconto inicial | OPERACIONAL | — |
| PERDESCFIM | NUMBER(12,6) | % desconto final | OPERACIONAL | — |
| PERCOM | NUMBER(8,4) | % comissão | OPERACIONAL | — |
| TIPO | VARCHAR2(2) | Tipo de comissão | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | Código do departamento | OPERACIONAL | — |
| CODSEC | NUMBER(6,0) | Código da seção | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial na qual a comissão será válida. | OPERACIONAL | — |
| DTINICIO | DATE | Data do início de vigência. | OPERACIONAL | — |
| DTFIM | DATE | Data do final de vigência. | OPERACIONAL | — |
| TIPOVENDEDOR | VARCHAR2(1) | Informa se a comissão é diferenciada pelo tipo de vendedor. | OPERACIONAL | — |
| PERCOMEXT | NUMBER(8,4) | % de comissão RCA externo. | OPERACIONAL | — |
| PERCOMINT | NUMBER(8,4) | % de comissão RCA interno. | OPERACIONAL | — |
| DTCADASTRO | DATE | Data que o registro foi inserido na tabela. | OPERACIONAL | — |
| CODFUNCCADASTRO | NUMBER(8,0) | Código do funcionário que cadastrou a informação. | OPERACIONAL | — |
| DTULTALT | DATE | Data da última vez que o registro foi alterado. | OPERACIONAL | — |
| CODFUNCULTALT | NUMBER(8,0) | Código do funcionário que realizou a última alteração. | OPERACIONAL | — |
| CODLINHAPROD | NUMBER(6,0) | Código da Linha | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
