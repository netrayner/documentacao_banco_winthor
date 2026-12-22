# 📊 Tabela: PCREDECLIENTE

> **Descrição (Oracle):** Tabela de cadastro de Rede de Cliente.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODREDE | NUMBER(4,0) | Indica o código da rede. | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(60) | Indica a descrição da rede. | OPERACIONAL | — |
| DTCADASTRO | DATE | Indica a data de cadastro da rede. | OPERACIONAL | — |
| CODFUNCCAD | NUMBER(8,0) | Indica o funcionario que cadastrou o cliente. | OPERACIONAL | — |
| DTULTALT | DATE | Indica a data da última alteração. | OPERACIONAL | — |
| CODFUNCULTALT | NUMBER(8,0) | Indica o funcionario que fez a ultima alteração. | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| DATAALTERACAO | DATE | Indica a data que a tabela foi alterada | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
