# 📊 Tabela: PCPHILIPMORRISAPIEXEC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMEROINDICE | NUMBER(9,0) | Número do índice | CHAVE PRIMÁRIA (PK) | — |
| DATAGERACAO | DATE | Data geração | OPERACIONAL | — |
| DATAMOVIMENTO | DATE | Data movimento | OPERACIONAL | — |
| CODIGODISTRIBUIDOR | VARCHAR2(10) | Código distribuidor | OPERACIONAL | — |
| LISTAFILIAIS | VARCHAR2(255) | Lista de filiais | OPERACIONAL | — |
| CAMINHOJSON | VARCHAR2(255) | Caminho do arquivo JSON | OPERACIONAL | — |
| STATUS | NUMBER(1,0) | Status do envio | OPERACIONAL | — |
| RETORNO | CLOB | Dados do retorno | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
