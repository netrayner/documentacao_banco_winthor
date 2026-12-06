# 📊 Tabela: PCINTEGRACAOEXEC

### Estrutura de Colunas e Restrições

          Tabela     Coluna  Tipo/Tamanho              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINTEGRACAOEXEC   DATAACAO  TIMESTAMP(6) Data em que a ação foi executada            OPERACIONAL                        —
PCINTEGRACAOEXEC INTEGRACAO VARCHAR2(255)   Integração que realizou a ação            OPERACIONAL                        —
PCINTEGRACAOEXEC     VERSAO  VARCHAR2(80)             Versão da Integração            OPERACIONAL                        —
PCINTEGRACAOEXEC  DESCRICAO VARCHAR2(255)  Descrição da operação realizada            OPERACIONAL                        —
PCINTEGRACAOEXEC     STATUS  VARCHAR2(20)   Status de execução da operação            OPERACIONAL                        —
PCINTEGRACAOEXEC    PAYLOAD          CLOB            Payload da Integração            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*