# 📊 Tabela: PCCARDAPIOGRUPOAMBIENTES

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODGRUPOAMBIENTE | NUMBER(6,0) | Codigo Grupo Ambiente | CHAVE PRIMÁRIA (PK) | — |
| CODGRUPO | NUMBER(6,0) | Codigo Grupo | CHAVE ESTRANGEIRA (FK) | [PCCARDAPIOGRUPO](PCCARDAPIOGRUPO.md) |
| CODAMBIENTE | NUMBER(6,0) | Codigo Ambiente | CHAVE ESTRANGEIRA (FK) | [PCCARDAPIOAMBIENTES](PCCARDAPIOAMBIENTES.md) |
| CODIMP | NUMBER(6,0) | Cod.Impressora | CHAVE ESTRANGEIRA (FK) | [PCIMPRESSORAS](PCIMPRESSORAS.md) |
| CODIMPANT | NUMBER(4,0) | Cod.Impressora Anterior | CHAVE ESTRANGEIRA (FK) | [PCIMPRESSORAS](PCIMPRESSORAS.md) |
| CODIMPMOBILE | NUMBER(6,0) | Cód. impressora quando solicitado por Disp.móvel | CHAVE ESTRANGEIRA (FK) | [PCIMPRESSORAS](PCIMPRESSORAS.md) |

---
*Documentação gerada automaticamente.*
