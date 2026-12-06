# 📊 Tabela: PCSUGALTCOMISSAOC

### Estrutura de Colunas e Restrições

           Tabela        Coluna Tipo/Tamanho                                                                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSUGALTCOMISSAOC  CODALTERACAO NUMBER(10,0)                                                    Indica o código da alteração de sugestão gerada.    CHAVE PRIMÁRIA (PK)                        —
PCSUGALTCOMISSAOC     CODFILIAL  VARCHAR2(2)                               Indica o código da filial para a sugestão de alteração para comissão.            OPERACIONAL                        —
PCSUGALTCOMISSAOC NUMTRANSVENDA NUMBER(10,0)        Indica o número da transação de venda da nota fiscal da sugestão de alteração para comissão.            OPERACIONAL                        —
PCSUGALTCOMISSAOC       CODUSUR  NUMBER(4,0)                       Indica o código do RCA da nota fiscal da sugestão de alteração para comissão.            OPERACIONAL                        —
PCSUGALTCOMISSAOC  CODMOTORISTA  NUMBER(8,0) Indica o código do motorista do carregamento da nota fiscal da sugestão de alteração para comissão.            OPERACIONAL                        —
PCSUGALTCOMISSAOC     VLTOTALNF NUMBER(18,6)                         Indica o valor total da nota fiscal da sugestão de alteração para comissão.            OPERACIONAL                        —
PCSUGALTCOMISSAOC     PERCLUCRO  NUMBER(8,4)                 Indica o percentual de lucro da nota fiscal da sugestão de alteração para comissão.            OPERACIONAL                        —
PCSUGALTCOMISSAOC   VALORDIFMOT NUMBER(18,6)                Indica o valor da diferença após a alteração do percentual de comissão do motorista.            OPERACIONAL                        —
PCSUGALTCOMISSAOC   VALORDIFRCA NUMBER(18,6)                    Indica o valor da diferença após a alteração do percentual de comissão para RCA.            OPERACIONAL                        —
PCSUGALTCOMISSAOC      SITUACAO  VARCHAR2(1)          Indica a situação da sugestão valores possíveis [P] Pendente, [R] Rejeitada e [A] Aprovada            OPERACIONAL                        —
PCSUGALTCOMISSAOC       DTFECHA         DATE                                                            Indica a data de fechamento da sugestão.            OPERACIONAL                        —
PCSUGALTCOMISSAOC          DATA         DATE                                                               Indica a data de geração da sugestão.            OPERACIONAL                        —
PCSUGALTCOMISSAOC  CODFUNCFECHA  NUMBER(8,0)                       Indica o código do usuário responsável por realizar o fechamento da sugestão.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*