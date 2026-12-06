# 📊 Tabela: PCCONTRATOEMPRESTIMO

### Estrutura de Colunas e Restrições

              Tabela                   Coluna  Tipo/Tamanho                                                                                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONTRATOEMPRESTIMO NUMSEQCONTRATOEMPRESTIMO  NUMBER(10,0)                                                                                 Número sequencial do contrato            OPERACIONAL                        —
PCCONTRATOEMPRESTIMO              NUMCONTRATO  VARCHAR2(20)                                                                       Número do contrato de empréstimo FINIMP            OPERACIONAL                        —
PCCONTRATOEMPRESTIMO               DTCONTRATO          DATE                                                                         Data do contrato de empréstimo FINIMP            OPERACIONAL                        —
PCCONTRATOEMPRESTIMO             TIPOCONTRATO   VARCHAR2(1)                                                                                              Tipo do contrato            OPERACIONAL                        —
PCCONTRATOEMPRESTIMO         MOEDAESTRANGEIRA   NUMBER(6,0)                                                                     Código da moeda estrangeira de negociação            OPERACIONAL                        —
PCCONTRATOEMPRESTIMO                DTCOTACAO          DATE                                                            Data da cotação da moeda estrangeira de negociação            OPERACIONAL                        —
PCCONTRATOEMPRESTIMO                 PRAZOPER   NUMBER(4,0)                                                                        Prazo da operação do empréstimo FINIMP            OPERACIONAL                        —
PCCONTRATOEMPRESTIMO                   TXJURO  NUMBER(12,2)                                                                                                 Taxa de juros            OPERACIONAL                        —
PCCONTRATOEMPRESTIMO                CODFORNEC   NUMBER(6,0)                                                                                        Código parceiro(banco)            OPERACIONAL                        —
PCCONTRATOEMPRESTIMO                 CODBANCO   NUMBER(4,0)                                                    Código do caixa/banco (não utilizado no empréstimo FINIMP)            OPERACIONAL                        —
PCCONTRATOEMPRESTIMO               OBSERVACAO VARCHAR2(200)                                                                            Observações definidas pelo usuário            OPERACIONAL                        —
PCCONTRATOEMPRESTIMO                 VLRTOTAL  NUMBER(12,2)                                                                            Valor total do empréstimo em reais            OPERACIONAL                        —
PCCONTRATOEMPRESTIMO           TIPOEMPRESTIMO   VARCHAR2(1)                                                                                            Tipo do emprestimo            OPERACIONAL                        —
PCCONTRATOEMPRESTIMO            MOEDANACIONAL   VARCHAR2(1) Gravar sempre 'S' se o empréstimo foi adquirido em moeda nacional e 'N' se foi adquirido em moeda estrangeira            OPERACIONAL                        —
PCCONTRATOEMPRESTIMO           VALORPRINCIPAL  NUMBER(14,2)                                                                                  Valor principal do contrato.            OPERACIONAL                        —
PCCONTRATOEMPRESTIMO    JUROSMOEDAESTRANGEIRA   VARCHAR2(1)                                                    Informar se utiliza juros de moeda estrangeira no contrato            OPERACIONAL                        —
PCCONTRATOEMPRESTIMO                 VLRJUROS  NUMBER(12,2)                                                   Valor dos juros, relacionado ao campo JUROSMOEDAESTRANGEIRA            OPERACIONAL                        —
PCCONTRATOEMPRESTIMO      CONTROLASALDOFORNEC   VARCHAR2(1)                                                                                Controlar saldo por fornecedor            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*