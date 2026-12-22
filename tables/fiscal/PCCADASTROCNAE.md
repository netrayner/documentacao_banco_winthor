# 📊 Tabela: PCCADASTROCNAE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código sequencial | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(1000) | Descrição do CNAE | OPERACIONAL | — |
| CNAE | VARCHAR2(1000) | Código CNAE | OPERACIONAL | — |
| NCM | VARCHAR2(60) | Código NCM | OPERACIONAL | — |
| ALIQUOTA | NUMBER(18,2) | Alíquota Referencia | OPERACIONAL | — |
| MESANO | VARCHAR2(7) | Mês/Ano Referencia | OPERACIONAL | — |
| CODIGOCNAE | VARCHAR2(8) | Código de Atividade | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
