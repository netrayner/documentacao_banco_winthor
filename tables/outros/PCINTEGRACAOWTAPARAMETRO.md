# 📊 Tabela: PCINTEGRACAOWTAPARAMETRO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER | Identificador do parâmetro | CHAVE PRIMÁRIA (PK) | — |
| SERVICO | VARCHAR2(80) | Identificador do serviço da integração | OPERACIONAL | — |
| VERSAOORIGEM | VARCHAR2(20) | Versão que originou o parâmetro | OPERACIONAL | — |
| PARAMETRO | VARCHAR2(255) | Chave do parâmetro | OPERACIONAL | — |
| VALOR | VARCHAR2(4000) | Valor do parâmetro | OPERACIONAL | — |
| CODIGOFILIAL | VARCHAR2(80) | Código filial vinculada | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
