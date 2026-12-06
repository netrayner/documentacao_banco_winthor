# 📊 Tabela: PCINTEGRACAOWMS

### Estrutura de Colunas e Restrições

         Tabela              Coluna Tipo/Tamanho                                                                                                                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINTEGRACAOWMS               NUMOS NUMBER(12,0)                                                                                                                                            Número da O.S.            OPERACIONAL                        —
PCINTEGRACAOWMS        COD_ENDERECO  NUMBER(8,0)                                                                                                                                        Codigo do endereço            OPERACIONAL                        —
PCINTEGRACAOWMS QUANTIDADE_SEPARADA NUMBER(20,8)                                                                                                                                       Quantidade Separada            OPERACIONAL                        —
PCINTEGRACAOWMS          CODFUNC_OS  NUMBER(8,0)                                                                                                                                     Código do Funcionario            OPERACIONAL                        —
PCINTEGRACAOWMS     TIPO_INTEGRACAO  NUMBER(1,0)                                                                                                                                        Tipo de Integração            OPERACIONAL                        —
PCINTEGRACAOWMS           NUMPALETE  NUMBER(6,0)                                                                                                                                          Número do palete            OPERACIONAL                        —
PCINTEGRACAOWMS              SEQUMA  NUMBER(3,0)                                                                                                                                 Sequência de movimentação            OPERACIONAL                        —
PCINTEGRACAOWMS           CODIGOUMA NUMBER(14,0)                                                                                                                                             Código da UMA            OPERACIONAL                        —
PCINTEGRACAOWMS         NUMTRANSWMS NUMBER(10,0)                                                                                                                                Número de transação no WMS            OPERACIONAL                        —
PCINTEGRACAOWMS        NUMAGRUPADOR NUMBER(10,0)                                                                                                                          Número do equipamento agrupador.            OPERACIONAL                        —
PCINTEGRACAOWMS     NUMVOLAGRUPADOR  NUMBER(4,0)                                                                                                                            Número do volume no agrupador.            OPERACIONAL                        —
PCINTEGRACAOWMS   COD_ENDERECO_ORIG  NUMBER(8,0) Endereço que foi gerado pelo endereçamento do ERP, este campo irá receber a informação de quando for alterado o COD_ENDERECO na execução da OS pelo VOICE            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*