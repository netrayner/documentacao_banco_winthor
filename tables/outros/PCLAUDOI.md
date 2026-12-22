# 📊 Tabela: PCLAUDOI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDLAUDO | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(8,0) | Código do Produto. | OPERACIONAL | — |
| DESCRICAOPADRAO | VARCHAR2(40) | Descrição da análise. | OPERACIONAL | — |
| VALORPADRAO | VARCHAR2(40) | Valor padrão da análise. | OPERACIONAL | — |
| VERSAO | NUMBER(8,0) | Versão das especificações. | OPERACIONAL | — |
| DTLANC | DATE | Data de cadastro do laudo. | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Funcionário responsável. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial do lote. | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Número do lote do produto. | OPERACIONAL | — |
| RESULTADOANALISE | VARCHAR2(40) | Valor padrão da análise. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
