# 📊 Tabela: PCCONFIGFILIALECOMMERCE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Identificador de registro | CHAVE PRIMÁRIA (PK) | — |
| FILIALID | NUMBER(10,0) | Identificador da filial no ecommerce | CHAVE ESTRANGEIRA (FK) | [PCFILIALECOMMERCE](PCFILIALECOMMERCE.md) |
| CONFIGURACAOID | NUMBER(10,0) | Indentificador da configuração | OPERACIONAL | — |
| VALOR | VARCHAR2(250) | Valores configurados | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
