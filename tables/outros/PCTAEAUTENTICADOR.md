# 📊 Tabela: PCTAEAUTENTICADOR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODAUTENTICADOR | NUMBER(6,0) | ID da tabela. | CHAVE PRIMÁRIA (PK) | — |
| USUARIO | VARCHAR2(100) | Usuário para a autenticação na API do TAE. | OPERACIONAL | — |
| SENHA | VARCHAR2(100) | Senha para a autenticação na API do TAE. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial que a autenticação está vinculado. | CHAVE ESTRANGEIRA (FK) | [PCFILIAL](../core/PCFILIAL.md) |
| CODSETOR | NUMBER(6,0) | Código do setor que a autenticação está vinculado. | CHAVE ESTRANGEIRA (FK) | [PCSETOR](PCSETOR.md) |

---
*Documentação gerada automaticamente.*
