# 📊 Tabela: PCBAIRRO

> **Descrição (Oracle):** Tabela de apuração do Livro de ICMS DIEF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODBAIRRO | NUMBER(6,0) | Código do bairro a ser cadastrado. | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(150) | Descrição do bairro. | OPERACIONAL | — |
| UF | VARCHAR2(2) | Identifica a UF do bairro | OPERACIONAL | — |
| CODCIDADE | NUMBER(6,0) | Identifica a Cidade Do bairro | OPERACIONAL | — |
| VLTXENTREGA | NUMBER(18,6) | Identifica o valor da Taxa de Entrega para o bairro | OPERACIONAL | — |
| FATORMULTIPLICADOR | NUMBER(18,6) | Identifica o fator multiplicador para o bairro | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
