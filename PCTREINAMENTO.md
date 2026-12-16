# 📊 Tabela: PCTREINAMENTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DESCRICAO | VARCHAR2(100) | Descrição do Treinamento | OPERACIONAL | — |
| ORDEM | NUMBER(4,0) | Ordem do Treinamento | OPERACIONAL | — |
| CODMODULO | NUMBER(4,0) | Código do Modulo Treinamento | CHAVE ESTRANGEIRA (FK) | [PCMODTREINAMENTO](PCMODTREINAMENTO.md) |
| ENDERECO | VARCHAR2(500) | Endereço(link) do treinamento | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de Inclusão | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
