# 📊 Tabela: PCINVENTCIAP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMINVENTARIO | NUMBER(10,0) | Número do inventário | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | — |
| QTESTGER | NUMBER(18,6) | Quantidade do estoque atual | OPERACIONAL | — |
| QTCONTAGEM | NUMBER(18,6) | Quantidade encontrada do produto | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de inclusão do inventário | OPERACIONAL | — |
| CODFUNCINCLUSAO | NUMBER(8,0) | Código do usuário que incluiu o inventário | OPERACIONAL | — |
| DTMODIFICACAO | DATE | Data de modificação | OPERACIONAL | — |
| CODFUNCMODIFICACAO | NUMBER(8,0) | Código do usuário que modificou | OPERACIONAL | — |
| DTAPLICACAO | DATE | Data da aplicação | OPERACIONAL | — |
| CODFUNCAPLICACAO | NUMBER(8,0) | Código do funcionário que aplicou o inventário | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número de transação de entrada gerado | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número de transação de saída gerado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
