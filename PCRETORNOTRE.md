# 📊 Tabela: PCRETORNOTRE

### Estrutura de Colunas e Restrições

      Tabela     Coluna  Tipo/Tamanho                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRETORNOTRE         ID  NUMBER(10,0)                       Identificador da tabela    CHAVE PRIMÁRIA (PK)                        —
PCRETORNOTRE       TIPO VARCHAR2(100)            TIPO DA MENSAGEM DOSISTEMA EXTERNO            OPERACIONAL                        —
PCRETORNOTRE    ENVIADO VARCHAR2(100)          Identifica se a mensagem foi enviada            OPERACIONAL                        —
PCRETORNOTRE IDMENSAGEM VARCHAR2(100)             ID da mensagem do sistema externo            OPERACIONAL                        —
PCRETORNOTRE     CODIGO  NUMBER(10,0) Código a ser retornado para o sistema externo            OPERACIONAL                        —
PCRETORNOTRE   IDVIAGEM  NUMBER(10,0)    Identificador da viagem do sistema externo            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*