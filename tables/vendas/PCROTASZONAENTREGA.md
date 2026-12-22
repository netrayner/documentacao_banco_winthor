# 📊 Tabela: PCROTASZONAENTREGA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODZONAENTREGA | NUMBER(3,0) | Código da Zona de Entrega | CHAVE ESTRANGEIRA (FK) | [PCZONASENTREGA](PCZONASENTREGA.md) |
| CODROTA | NUMBER(4,0) | Código da Rota | CHAVE PRIMÁRIA (PK) | [PCROTAEXP](../core/PCROTAEXP.md) |

---
*Documentação gerada automaticamente.*
