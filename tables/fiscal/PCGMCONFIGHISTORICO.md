# 📊 Tabela: PCGMCONFIGHISTORICO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código sequêncial da relação com as parametrizações | CHAVE PRIMÁRIA (PK) | — |
| CODPARAMMETA | NUMBER(10,0) | código da parametrização que ira utilizar os dados histórivos | CHAVE ESTRANGEIRA (FK) | [PCGMPARAMMETA](../vendas/PCGMPARAMMETA.md) |
| CODPARAMMETAHISTORICO | NUMBER(10,0) | código da parametrização que será utilizada como dado histórico | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
