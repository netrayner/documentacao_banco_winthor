# 📊 Tabela: PCLAYOUTBOLEPIX

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Chave primária | CHAVE PRIMÁRIA (PK) | — |
| BANCO | NUMBER(4,0) | Código do Banco | OPERACIONAL | — |
| FILIAL | VARCHAR2(2) | Código de filial | OPERACIONAL | — |
| CODMENSAGEM | NUMBER(10,0) | Chave estrangeira da PCMENSAGENSBOLEPIX | CHAVE ESTRANGEIRA (FK) | [PCMENSAGENSBOLEPIX](PCMENSAGENSBOLEPIX.md) |
| ORDEMNOBOLEPIX | NUMBER(2,0) | Ordem do layout no bolepix | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
