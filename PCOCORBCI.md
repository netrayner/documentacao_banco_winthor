# 📊 Tabela: PCOCORBCI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMBANCO | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODOCORRENCIA | VARCHAR2(2) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODSUBOCORRENCIA | VARCHAR2(4) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| TIPOOCORR | NUMBER(3,0) | Indica o tipo da ocorrência magnética. | CHAVE PRIMÁRIA (PK) | — |
| CODBANCO | NUMBER(4,0) | Código do Banco da Ocorrência | OPERACIONAL | — |
| CARTORIO | VARCHAR2(1) | Usado quando o banco retorna na subocorrencia se deve cobrar cartório | OPERACIONAL | — |
| PROTESTO | VARCHAR2(1) | Usado quando o banco retorna na subocorrencia se o título foi protestado. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
