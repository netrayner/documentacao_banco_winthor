# 📊 Tabela: PCEDITAISITENS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODEDITAL | NUMBER(9,0) | Código edital. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(9,0) | Código produto. | OPERACIONAL | — |
| DESCRICAO_AUXILIAR | VARCHAR2(4000) | Descrição auxiliar. | OPERACIONAL | — |
| LOTE | VARCHAR2(10) | Lote. | CHAVE PRIMÁRIA (PK) | — |
| NUMERO_ITEM | NUMBER(9,0) | Numero do Item. | CHAVE PRIMÁRIA (PK) | — |
| QUANTIDADE | NUMBER(10,0) | Quantidade. | OPERACIONAL | — |
| TIPO_DESCRICAO_AUXILIAR | CHAR(1) | Tipo da descrição auxiliar. | OPERACIONAL | — |
| CODUNIDADE | VARCHAR2(2) | Código unidade. | OPERACIONAL | — |
| UTILIZAR | CHAR(1) | Utilizar. | OPERACIONAL | — |
| CODMARCA | NUMBER(8,0) | Código Marca. | OPERACIONAL | — |
| UNIDADEPROPOSTA | VARCHAR2(3) | Unidade Proposta | OPERACIONAL | — |
| FATORCONVERSAO | NUMBER(30,16) | Fator Conversão | OPERACIONAL | — |
| LICITUSARDESONERAICM | VARCHAR2(1) | Licit Usar Desoneração ICM | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
