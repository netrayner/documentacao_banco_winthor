# 📊 Tabela: PCBAIRRODELIV

> **Descrição (Oracle):** Tabela de endereço de entrega do Autosserviço

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(6,0) | Codigo sequencial do bairro | CHAVE PRIMÁRIA (PK) | — |
| BAIRRO | VARCHAR2(150) | Nome do bairro de entrega | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| CODCIDADE | NUMBER(6,0) | Código da Cidade | OPERACIONAL | — |
| UF | VARCHAR2(2) | UF | OPERACIONAL | — |
| VLTXENTREGA | NUMBER(7,2) | Valor da Taxa de Entrega | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | A - Ativo; I - Inativo | OPERACIONAL | — |
| DTINATIVO | DATE | Data que o cadastro foi inativado | OPERACIONAL | — |
| CODFUNCINATIVO | NUMBER(6,0) | Código do Funcionário que inativou o cadastro | OPERACIONAL | — |
| MOTIVOINATIVO | VARCHAR2(60) | Motivo da inativação | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data de alteração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
