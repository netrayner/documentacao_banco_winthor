# 📊 Tabela: PCDEPENDENTES

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFORNEC | NUMBER(6,0) | Código do fornecedor | OPERACIONAL | — |
| CODDEPENDENTE | NUMBER(6,0) | Código do dependente | CHAVE PRIMÁRIA (PK) | — |
| CPF | VARCHAR2(11) | Número de Inscrição no CPF | OPERACIONAL | — |
| NOME | VARCHAR2(200) | Nome do dependente | OPERACIONAL | — |
| RELACAODEPENDENCIA | NUMBER(6,0) | Relação de dependência | OPERACIONAL | — |
| DESCRICAODEPENDENCIA | VARCHAR2(30) | Descrição da dependência | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
