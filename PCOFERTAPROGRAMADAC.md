# 📊 Tabela: PCOFERTAPROGRAMADAC

> **Descrição (Oracle):** Tabela de Cadastro de Ofertas Programadas.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da Filial. | OPERACIONAL | — |
| CODOFERTA | NUMBER(6,0) | Código da Oferta. | CHAVE PRIMÁRIA (PK) | — |
| DESCOFERTA | VARCHAR2(60) | Descrição da Oferta. | OPERACIONAL | — |
| DTINICIAL | DATE | Data Inicial. | OPERACIONAL | — |
| DTFINAL | DATE | Data Final. | OPERACIONAL | — |
| DTCANCEL | DATE | Data Cancelamento. | OPERACIONAL | — |
| MOTIVOCANCEL | VARCHAR2(80) | Motivo Cancelamento. | OPERACIONAL | — |
| CODFUNCCANCEL | NUMBER(8,0) | Código Funcionário Cancelamento. | OPERACIONAL | — |
| DTORIG | DATE | Data Origem. | OPERACIONAL | — |
| CODFUNCORIG | NUMBER(8,0) | Código Funcionário Origem. | OPERACIONAL | — |
| DTULTALTOFERTA | DATE | Data última alteraçãdo na oferta. | OPERACIONAL | — |
| CODFUNCULTALT | NUMBER(8,0) | Código Funcionário da última alteração. | OPERACIONAL | — |
| HORAINICIAL | DATE | Hora inicio oferta | OPERACIONAL | — |
| HORAFINAL | DATE | Hora final oferta | OPERACIONAL | — |
| VALIDACONVENIO | VARCHAR2(1) | Verificar se é valido para convênio | OPERACIONAL | — |
| CODTIPOOFERTA | NUMBER(6,0) | Código do tipo da oferta | OPERACIONAL | — |
| CODOFERTAORIGEM | NUMBER(6,0) | Define o código da oferta origem que foi replicada para outras filiais | OPERACIONAL | — |
| CODPRECOOFERTA | NUMBER(6,0) | Código do preço de oferta | OPERACIONAL | — |
| PRIORIDADEOFERTA | NUMBER(2,0) | Pedido a ser cancelado | OPERACIONAL | — |
| CODFILIALINTEGRACAO | NUMBER(3,0) | Código da Filial de Integração | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data de alteração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
