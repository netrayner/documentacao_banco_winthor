# 📊 Tabela: PCMALHAAGENDAMENTOROT

### Estrutura de Colunas e Restrições

               Tabela              Coluna Tipo/Tamanho                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMALHAAGENDAMENTOROT    CODMLHAGENROTINA  NUMBER(6,0) Código de identificação da rotina agendada            OPERACIONAL                        —
PCMALHAAGENDAMENTOROT CODMALHAAGENDAMENTO  NUMBER(6,0)     Código de identificação do agendamento            OPERACIONAL                        —
PCMALHAAGENDAMENTOROT     CODMALHAROTINAS  NUMBER(6,0) Código de identificação da rotina na malha            OPERACIONAL                        —
PCMALHAAGENDAMENTOROT            TIMEZONE TIMESTAMP(6)        Timezone  que é executada na rotina            OPERACIONAL                        —
PCMALHAAGENDAMENTOROT           CODFILIAL  VARCHAR2(2)                           Código da filial            OPERACIONAL                        —
PCMALHAAGENDAMENTOROT DATAHORAAGENDAMENTO TIMESTAMP(6) Hora prevista para ser iniciada a execução            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*