# 📊 Tabela: PCMONITORAMENTO

### Estrutura de Colunas e Restrições

         Tabela      Coluna   Tipo/Tamanho        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMONITORAMENTO   SEQUENCIA   NUMBER(12,0)         Sequence da tabela    CHAVE PRIMÁRIA (PK)                        —
PCMONITORAMENTO      ROTINA  VARCHAR2(200) Codigo da Rotina de origem            OPERACIONAL                        —
PCMONITORAMENTO EQUIPAMENTO  VARCHAR2(200)  Nome da Maquina de origem            OPERACIONAL                        —
PCMONITORAMENTO     USUARIO  VARCHAR2(100)          Usuário de Origem            OPERACIONAL                        —
PCMONITORAMENTO        DATA           DATE           Data do registro            OPERACIONAL                        —
PCMONITORAMENTO        HORA   VARCHAR2(10)           Hora do Registro            OPERACIONAL                        —
PCMONITORAMENTO       FONTE VARCHAR2(2000)            Fonte de Origem            OPERACIONAL                        —
PCMONITORAMENTO         LOG VARCHAR2(4000)             Log registrado            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*