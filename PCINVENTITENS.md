# 📊 Tabela: PCINVENTITENS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Código do produto inventariado | CHAVE PRIMÁRIA (PK) | — |
| CODENDERECO | NUMBER(8,0) | Código do endereço do produto | CHAVE PRIMÁRIA (PK) | — |
| NUMINVENT | NUMBER(10,0) | Número do inventário | CHAVE PRIMÁRIA (PK) | — |
| INVENTOS | NUMBER(10,0) | Número da OS usado no inventário | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de inclusão | OPERACIONAL | — |
| MATRICULA | NUMBER(10,0) | Usuário que incluiu | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
