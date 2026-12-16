# 📊 Tabela: PCOFERTAPROGRAMADAC_HIST

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATAALTER | DATE | Data de alteração | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| CODOFERTA | NUMBER(6,0) | Código da Oferta | OPERACIONAL | — |
| DESCOFERTA | VARCHAR2(60) | Descrição da Oferta | OPERACIONAL | — |
| DTINICIAL | DATE | Data inicial da oferta | OPERACIONAL | — |
| DTFINAL | DATE | Data final da oferta | OPERACIONAL | — |
| DTCANCEL | DATE | Data do cancelamento da oferta | OPERACIONAL | — |
| MOTIVOCANCEL | VARCHAR2(80) | Motivo do Cancelamento | OPERACIONAL | — |
| CODFUNCCANCEL | NUMBER(8,0) | Código funcionário cancelamento | OPERACIONAL | — |
| DTORIG | DATE | Data criação oferta | OPERACIONAL | — |
| CODFUNCORIG | NUMBER(8,0) | Código funcionário cadastro | OPERACIONAL | — |
| DTULTALTOFERTA | DATE | Data última alteração oferta | OPERACIONAL | — |
| CODFUNCULTALT | NUMBER(8,0) | Código funcionário ultima alteração | OPERACIONAL | — |
| HORAINICIAL | DATE | Hora inicial da oferta | OPERACIONAL | — |
| HORAFINAL | DATE | Hora final da oferta | OPERACIONAL | — |
| VALIDACONVENIO | VARCHAR2(1) | Valida Convênio | OPERACIONAL | — |
| CODTIPOOFERTA | NUMBER(6,0) | Código tipo oferta | OPERACIONAL | — |
| CODOFERTAORIGEM | NUMBER(6,0) | Código oferta origem | OPERACIONAL | — |
| CODPRECOOFERTA | NUMBER(6,0) | Código Preco oferta | OPERACIONAL | — |
| PRIORIDADEOFERTA | NUMBER(2,0) | Prioridade Oferta | OPERACIONAL | — |
| COMPUTADOR | VARCHAR2(150) | Computador Origem Alteração | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data alteração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
