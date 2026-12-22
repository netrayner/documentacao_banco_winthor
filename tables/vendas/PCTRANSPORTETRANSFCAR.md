# 📊 Tabela: PCTRANSPORTETRANSFCAR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMCARORIGEM | NUMBER(10,0) | Número do carregamento de origem | CHAVE PRIMÁRIA (PK) | — |
| NUMCARDESTINO | NUMBER(10,0) | Número do carregamento de destino | CHAVE PRIMÁRIA (PK) | — |
| TIPO | NUMBER(1,0) | Tipo da transferência | CHAVE PRIMÁRIA (PK) | — |
| NUMNOTA | NUMBER(10,0) | Número da nota selecionada para transferência | CHAVE PRIMÁRIA (PK) | — |
| VLFRETE | NUMBER(22,6) | Valor do frete | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| CODUSUARIO | NUMBER(8,0) | Código do usuário | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | numtransvenda nota de transferencia 905 | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
