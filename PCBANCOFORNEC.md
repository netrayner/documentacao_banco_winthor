# 📊 Tabela: PCBANCOFORNEC

> **Descrição (Oracle):** Tabela de Dados do Fornecedor para Operações Bancárias Internacionais

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFORNEC | NUMBER(6,0) | Código do Fornecedor. | CHAVE PRIMÁRIA (PK) | — |
| IBAN | VARCHAR2(20) | Identificação do código iBan. | CHAVE PRIMÁRIA (PK) | — |
| BANCO | VARCHAR2(10) | Identificação do Banco. | OPERACIONAL | — |
| AGENCIA | VARCHAR2(10) | Identificação da Agência. | OPERACIONAL | — |
| CONTACORRENTE | VARCHAR2(20) | Identificação conta corrente. | OPERACIONAL | — |
| SWIFT | VARCHAR2(20) | Código Swift emitido pelo banqueiro. | OPERACIONAL | — |
| ENDERECO | VARCHAR2(200) | Endereço completo da agência bancária. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
