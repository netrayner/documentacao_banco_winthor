# 📊 Tabela: PCB2BECOMMERCECONFIGURACAO

### Estrutura de Colunas e Restrições

                    Tabela    Coluna  Tipo/Tamanho        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCB2BECOMMERCECONFIGURACAO CODFILIAL   VARCHAR2(2)                  CODFILIAL            OPERACIONAL                        —
PCB2BECOMMERCECONFIGURACAO     TOKEN VARCHAR2(500)            TOKEN DA FILIAL            OPERACIONAL                        —
PCB2BECOMMERCECONFIGURACAO  LINKLOJA VARCHAR2(150)               LINK DO SITE            OPERACIONAL                        —
PCB2BECOMMERCECONFIGURACAO     ATIVO   NUMBER(1,0)         SITUAÇÃO DA FILIAL            OPERACIONAL                        —
PCB2BECOMMERCECONFIGURACAO     EMAIL VARCHAR2(100)           EMAIL DO CLIENTE            OPERACIONAL                        —
PCB2BECOMMERCECONFIGURACAO    CODCOB   VARCHAR2(4) COBRANCA PADRAO DO CLIENTE            OPERACIONAL                        —
PCB2BECOMMERCECONFIGURACAO  CODPLPAG   NUMBER(4,0)  PLANO DE PAGAMENTO PADRAO            OPERACIONAL                        —
PCB2BECOMMERCECONFIGURACAO  CODPRACA   NUMBER(6,0)    PRAÇA PADRAO DO CLIENTE            OPERACIONAL                        —
PCB2BECOMMERCECONFIGURACAO NUMREGIAO   NUMBER(4,0)    REGIAO PARADRAO CLIENTE            OPERACIONAL                        —
PCB2BECOMMERCECONFIGURACAO   CODUSUR   NUMBER(4,0)      RCA PADRAO DO CLIENTE            OPERACIONAL                        —
PCB2BECOMMERCECONFIGURACAO   CODATV1   NUMBER(6,0)  RAMO ATIVIDADE DO CLIENTE            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*