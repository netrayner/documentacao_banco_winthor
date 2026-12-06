# 📊 Tabela: PCMENSAGEMORCAMENTO

### Estrutura de Colunas e Restrições

             Tabela        Coluna  Tipo/Tamanho           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMENSAGEMORCAMENTO   CODMENSAGEM   NUMBER(4,0)            Código da mensagem    CHAVE PRIMÁRIA (PK)                        —
PCMENSAGEMORCAMENTO      MENSAGEM VARCHAR2(500)         Descrição da mensagem            OPERACIONAL                        —
PCMENSAGEMORCAMENTO    DTINCLUSAO          DATE              Data de inclusão            OPERACIONAL                        —
PCMENSAGEMORCAMENTO CODUSUARIOINC   NUMBER(8,0) Código do usuário que incluiu            OPERACIONAL                        —
PCMENSAGEMORCAMENTO   DTALTERACAO          DATE             Data de alteração            OPERACIONAL                        —
PCMENSAGEMORCAMENTO CODUSUARIOALT   NUMBER(8,0) Código do usuário que alterou            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*