# 📊 Tabela: PCSPEDECFREGRAS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(8,0) | Identificador único do registro (PK) | CHAVE PRIMÁRIA (PK) | — |
| CODIGO | NUMBER | Cód. da regra | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(400) | Descrição da conta, como "22C — Licença Maternidade" | OPERACIONAL | — |
| DTINI | DATE | Data de início do uso da regra | OPERACIONAL | — |
| DTFIM | DATE | Data de encerramento do uso da regra | OPERACIONAL | — |
| CAMPO_REF | VARCHAR2(50) | Campo de referência usado pelo PAV da Receita Federal | OPERACIONAL | — |
| NIVEL | VARCHAR2(5) | Obtido dos registro da Receita Federal. Ainda não está sendo usado | OPERACIONAL | — |
| FORMULA | VARCHAR2(4000) | Fórmula para avaliação da conta | OPERACIONAL | — |
| MENSAGEM | VARCHAR2(800) | Mensagem que poderá ser exibida na validação do SPED ECF | OPERACIONAL | — |
| REGISTRO | VARCHAR2(10) | Registro do SPED ECF que pertence esta regra, como "M300", "M350", "N600" | OPERACIONAL | — |
| CHAVE | VARCHAR2(10) | Cód. da conta no plano de contas do SPED ECF | OPERACIONAL | — |
| ANO | NUMBER(4,0) | Ano de referência | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
