# 📊 Tabela: PCESTOQUEDEPOSITO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da Filial | CHAVE PRIMÁRIA (PK) | — |
| CODDEPOSITO | NUMBER(10,0) | Código do Depósito | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(140) | Descrição do Depósito | OPERACIONAL | — |
| PADRAOVENDA | VARCHAR2(1) | Define se o depósito é padrão de venda | OPERACIONAL | — |
| PADRAOARMAZENAGEM | VARCHAR2(1) | Define se o depósito é padrão de armazenagem | OPERACIONAL | — |
| DTLANC | DATE | Data de Lançamento/Alteração | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Cod. Func. Lançamento/Alteração | OPERACIONAL | — |
| PADRAORETIRADA | VARCHAR2(1) | Indica que é um depósito padrão para retirada. | OPERACIONAL | — |
| PADRAOAVARIA | VARCHAR2(2) | Padrão de avaria do deposito | OPERACIONAL | — |
| PADRAOECOMMERCE | VARCHAR2(1) | DEPOSITO PADRÃO ECOMMERCE | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
