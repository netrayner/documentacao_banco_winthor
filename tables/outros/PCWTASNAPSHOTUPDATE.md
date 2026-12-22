# 📊 Tabela: PCWTASNAPSHOTUPDATE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| SNAPSHOTID | NUMBER(12,0) | Identificador da Atualização | CHAVE ESTRANGEIRA (FK) | [PCWTASNAPSHOT](PCWTASNAPSHOT.md) |
| NOME | VARCHAR2(40) | Nome do Pacote | OPERACIONAL | — |
| VERSAO | VARCHAR2(20) | Versão do Pacote | OPERACIONAL | — |
| REPOSITORIO | VARCHAR2(255) | Repositório do Pacote | OPERACIONAL | — |
| ACAO | VARCHAR2(20) | Ação realizada na atualização | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
