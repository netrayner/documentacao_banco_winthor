# 📊 Tabela: PCSPEDECFVERSOES

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| REGISTRO | VARCHAR2(10) | Registro do SPED ECF que pertence esta conta, como "M300", "M350", "N600" | CHAVE PRIMÁRIA (PK) | — |
| VERSAO | NUMBER | Versão do plano conforme os arquivos da Receita Federal | CHAVE PRIMÁRIA (PK) | — |
| REGRA | CHAR(1) | Indica se é regra ou plano do PAV da Receita Federal: S = regra ou N = plano | CHAVE PRIMÁRIA (PK) | — |
| DTVERSAO | DATE | Data de cadastro da versão do registro do SPED ECF | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
