# 📊 Tabela: PCJUSTIFICATIVANOTIFICACOES

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| SEQUENCIA | NUMBER(10,0) | Sequencial de justificativa | CHAVE ESTRANGEIRA (FK) | [PCNOTIFICACOES](../outros/PCNOTIFICACOES.md) |
| JUSTIFICATIVA | VARCHAR2(2000) | Justificativa da notificação | OPERACIONAL | — |
| NUMEROSOLICITACAO | VARCHAR2(20) | Número da solicitação changepoint | OPERACIONAL | — |
| CODIGOUSUARIOINCLUSAO | NUMBER(8,0) | Código do usuário da inclusão da notificação | OPERACIONAL | — |
| CODIGOUSUARIOGESTAO | NUMBER(8,0) | Código do usuário gestor da notificação | OPERACIONAL | — |
| MOTIVOREJEICAO | VARCHAR2(2000) | Motivo da Rejeição do Recall para a Rotina | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
