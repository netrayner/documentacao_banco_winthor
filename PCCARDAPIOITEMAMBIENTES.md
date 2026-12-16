# 📊 Tabela: PCCARDAPIOITEMAMBIENTES

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODITEMAMBIENTE | NUMBER(6,0) | Codigo Grupo Impressora | CHAVE PRIMÁRIA (PK) | — |
| CODITEM | NUMBER(6,0) | Codigo Grupo | OPERACIONAL | — |
| CODAMBIENTE | NUMBER(6,0) | Codigo Filial | CHAVE ESTRANGEIRA (FK) | [PCCARDAPIOAMBIENTES](PCCARDAPIOAMBIENTES.md) |
| CODIMP | NUMBER(6,0) | Cod.Impressora | CHAVE ESTRANGEIRA (FK) | [PCIMPRESSORAS](PCIMPRESSORAS.md) |
| CODIMPANT | NUMBER(4,0) | Sem descrição | CHAVE ESTRANGEIRA (FK) | [PCIMPRESSORAS](PCIMPRESSORAS.md) |
| CODIMPMOBILE | NUMBER(6,0) | Cód. impressora quando solicitado por Disp.móvel | CHAVE ESTRANGEIRA (FK) | [PCIMPRESSORAS](PCIMPRESSORAS.md) |

---
*Documentação gerada automaticamente.*
