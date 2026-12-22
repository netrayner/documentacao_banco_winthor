# 📊 Tabela: PCINTEGRACAOCLASSEMETODO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Chave primária da tabela | CHAVE PRIMÁRIA (PK) | — |
| IDINTEGRACAODADOSCLASSE | NUMBER(10,0) | Armazena o id da classe/plugin | CHAVE ESTRANGEIRA (FK) | [PCINTEGRACAODADOSCLASSE](PCINTEGRACAODADOSCLASSE.md) |
| IDINTEGRACAODADOSMETODO | NUMBER(10,0) | Armezena o id do método | CHAVE ESTRANGEIRA (FK) | [PCINTEGRACAODADOSMETODO](PCINTEGRACAODADOSMETODO.md) |

---
*Documentação gerada automaticamente.*
