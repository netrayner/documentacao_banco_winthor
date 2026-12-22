# 📊 Tabela: PCOPERADORACEL

> **Descrição (Oracle):** Tabela armazenas as informações das Operadoras de Celular.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODOPERRECARGACEL | NUMBER(14,0) | Cód de retorno da operadora de celular. | CHAVE PRIMÁRIA (PK) | — |
| OPERADORA | VARCHAR2(100) | Nome da Operadora de Celular(vivo, tim, etc...). | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Codigo da Conta gerencial da PCCONTA. | OPERACIONAL | — |
| CODHIST | NUMBER(4,0) | Codigo do Historico da PCHIST. | OPERACIONAL | — |
| HISTCOMPL | VARCHAR2(200) | Complemento do historico a ser lançado na PCLANC. | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Codigo do Fornecedor a ser lançado na PCLANC. | OPERACIONAL | — |
| PRAZO | NUMBER(4,0) | Prazo de vencimento a ser informado na PCLANC. | OPERACIONAL | — |
| PERCDESC | NUMBER(5,2) | Percentual do valor da recarga a ser repassado para o fornecedor do serviço. | OPERACIONAL | — |
| TIPOOPERADORA | VARCHAR2(3) | Tipo de Operadora de recargar | OPERACIONAL | — |
| DIAMESRECARGA | NUMBER(2,0) | Dia do mês para recarga gás | OPERACIONAL | — |
| DIASEMANARECARGA | VARCHAR2(15) | Dia da semana recarga gás | OPERACIONAL | — |
| TIPOCORBAN | VARCHAR2(4) | Layout correspondente bancário | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
