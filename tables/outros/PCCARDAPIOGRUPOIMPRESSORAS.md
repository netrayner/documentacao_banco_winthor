# 📊 Tabela: PCCARDAPIOGRUPOIMPRESSORAS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODGRUPOIMP | NUMBER(6,0) | Codigo Grupo Impressora | CHAVE PRIMÁRIA (PK) | — |
| CODGRUPO | NUMBER(6,0) | Codigo Grupo | CHAVE ESTRANGEIRA (FK) | [PCCARDAPIOGRUPO](PCCARDAPIOGRUPO.md) |
| CODFILIAL | VARCHAR2(2) | Codigo Filial | CHAVE ESTRANGEIRA (FK) | [PCFILIAL](../core/PCFILIAL.md) |
| CODIMP | NUMBER(6,0) | Cod.Impressora | CHAVE ESTRANGEIRA (FK) | [PCIMPRESSORAS](PCIMPRESSORAS.md) |
| CODIMPANT | NUMBER(4,0) | Sem descrição | CHAVE ESTRANGEIRA (FK) | [PCIMPRESSORAS](PCIMPRESSORAS.md) |
| CODIMPMOBILE | NUMBER(6,0) | Cód. impressora quando solicitado por Disp.móvel | CHAVE ESTRANGEIRA (FK) | [PCIMPRESSORAS](PCIMPRESSORAS.md) |

---
*Documentação gerada automaticamente.*
