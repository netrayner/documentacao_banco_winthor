# 📊 Tabela: PCLAUDOC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDLAUDO | NUMBER(8,0) | Identificação do Laudo. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(8,0) | Código do Produto. | OPERACIONAL | — |
| DESCRICAOPADRAO | VARCHAR2(40) | Descrição da análise. | OPERACIONAL | — |
| VALORPADRAO | VARCHAR2(40) | Valor padrão da análise. | OPERACIONAL | — |
| VERSAO | NUMBER(8,0) | Versão das especificações. | OPERACIONAL | — |
| DTLANC | DATE | Data de cadastro do laudo. | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Funcionário responsável. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
