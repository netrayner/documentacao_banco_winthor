# 📊 Tabela: PCDOCREFIMPXML

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Identificador unico do registro | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSACAO | NUMBER(10,0) | Numero da transacao da operacao atual. Numtransvenda ou Numtransent | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Tipo da nota de origem. E para entrada ou S para saida | OPERACIONAL | — |
| CHAVENFEREF | VARCHAR2(44) | Chave de acesso de 44 digitos da nota fiscal referenciada | OPERACIONAL | — |
| NUMNOTAREF | NUMBER(10,0) | Numero da nota fiscal referenciada | OPERACIONAL | — |
| SERIEREF | VARCHAR2(3) | Serie da nota fiscal referenciada | OPERACIONAL | — |
| DTEMISSAOREF | DATE | Data de emissao da nota fiscal vinculada | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
