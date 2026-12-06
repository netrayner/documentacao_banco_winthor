# 📊 Tabela: PCWMSCAIXA

### Estrutura de Colunas e Restrições

    Tabela        Coluna  Tipo/Tamanho                                                                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCWMSCAIXA      CODCAIXA   NUMBER(8,0)                                                                                     Código da Caixa.            OPERACIONAL                        —
PCWMSCAIXA     DESCRICAO VARCHAR2(100)                                                                                  Descrição da Caixa.            OPERACIONAL                        —
PCWMSCAIXA        ALTURA   NUMBER(8,2)                                                                                     Altura da Caixa.            OPERACIONAL                        —
PCWMSCAIXA       LARGURA   NUMBER(8,2)                                                                                    Largura da Caixa.            OPERACIONAL                        —
PCWMSCAIXA   COMPRIMENTO   NUMBER(8,2)                                                                                Comprimento da Caixa.            OPERACIONAL                        —
PCWMSCAIXA        VOLUME  NUMBER(15,8)                                                                                    Volume da Caixa .            OPERACIONAL                        —
PCWMSCAIXA      SITUACAO   VARCHAR2(1)                                                                                   Situação da Caixa.            OPERACIONAL                        —
PCWMSCAIXA       TAMANHO   VARCHAR2(1)                                                Tamanho da caixa - P - Pequena ,M - Média, G - Grande            OPERACIONAL                        —
PCWMSCAIXA MATERIALCAIXA   VARCHAR2(2)                                                       Material da caixa: PA - PAPELÃO, PL - PLÁSTICA            OPERACIONAL                        —
PCWMSCAIXA    RETORNAVEL   VARCHAR2(1)                                                             Se caixa é retornável: S - Sim, N - Não.            OPERACIONAL                        —
PCWMSCAIXA        STATUS   VARCHAR2(1) D  - Disponível,  U - Utilizado, C - Em Conferencia, T - Em Trânsito, A - Avariado,  E - Extraviado.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*