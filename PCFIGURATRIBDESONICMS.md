# 📊 Tabela: PCFIGURATRIBDESONICMS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(8,0) | Código | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(50) | Descrição | OPERACIONAL | — |
| CST | NUMBER(3,0) | Cst | OPERACIONAL | — |
| MOTIVODESONERACAO | NUMBER(3,0) | Motivo da desoneração | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código Filial | OPERACIONAL | — |
| TIPOCLIENTE | VARCHAR2(5) | Sem descrição | OPERACIONAL | — |
| CODFILIALFIGURAORIGEM | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFIGURAORIGEM | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| DESCONSIDERAR_SUFRAMA_DESCICMS | VARCHAR2(1) | Desconsidera o valor suframa ou desconto de icms da base de cálculo para desoneração | OPERACIONAL | — |
| INCLUIRICMSBASEDESONERACAO | VARCHAR2(1) | Incluir percentual de icms normal na base da desoneração. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
