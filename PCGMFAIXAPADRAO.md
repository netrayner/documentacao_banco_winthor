# 📊 Tabela: PCGMFAIXAPADRAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código da faixa padrão | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(200) | Descrição da faixa padrão | OPERACIONAL | — |
| CODPERFIL | NUMBER(10,0) | Código do perfil da faixa padrão | CHAVE ESTRANGEIRA (FK) | [PCGMPERFIL](PCGMPERFIL.md) |
| CODINDICADOR | NUMBER(10,0) | Código do indicador da faixa padrão | CHAVE ESTRANGEIRA (FK) | [PCGMPERFIL](PCGMPERFIL.md) |
| DATAEXCLUSAO | DATE | Data da exclusão | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
