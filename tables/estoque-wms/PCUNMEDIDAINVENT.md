# 📊 Tabela: PCUNMEDIDAINVENT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPARAM | NUMBER(10,0) | Código da parametrização | CHAVE PRIMÁRIA (PK) | [PCPARAMETROINVENT](PCPARAMETROINVENT.md) |
| UNMEDIDA | CHAR(1) | Unidade de medida da contagem do inventário | CHAVE PRIMÁRIA (PK) | — |
| TIPOENDER | CHAR(2) | Tipo de endereço da configuração | CHAVE PRIMÁRIA (PK) | — |
| UTILIZADO | CHAR(1) | Informa se a unidade de medida está sendo utilizada na configuração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
