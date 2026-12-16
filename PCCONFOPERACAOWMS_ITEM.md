# 📊 Tabela: PCCONFOPERACAOWMS_ITEM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODOPERACAO | NUMBER(4,0) | Código da operação | CHAVE PRIMÁRIA (PK) | — |
| TIPOCONFIGURACAO | VARCHAR2(100) | Tipo de configuração do ítem | CHAVE PRIMÁRIA (PK) | — |
| SEQUENCIA | NUMBER(4,0) | Sequencia dos valores | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(100) | Descrição do ítem | OPERACIONAL | — |
| VALOR | VARCHAR2(100) | Valor definido pro ítem | OPERACIONAL | — |
| TIPOCAMPO | VARCHAR2(1) | Tipo do campo do ítem | CHAVE PRIMÁRIA (PK) | — |
| DTCADASTRO | DATE | Data do cadastro | OPERACIONAL | — |
| DTALTERACAO | DATE | Data da alteração | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data da exclusão | OPERACIONAL | — |
| CODUSUARIOCAD | NUMBER(8,0) | Código do usuário que cadastrou | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código do usuário que alterou | OPERACIONAL | — |
| CODUSUARIOEXC | NUMBER(8,0) | Código do usuário que excluiu | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
