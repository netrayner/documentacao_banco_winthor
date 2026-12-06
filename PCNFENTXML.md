# 📊 Tabela: PCNFENTXML

### Estrutura de Colunas e Restrições

    Tabela      Coluna Tipo/Tamanho                                                                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCNFENTXML        CNPJ VARCHAR2(18)                                       Gravar o CNPJ do Fornecedor\tGravar o CNPJ do Fornecedor            OPERACIONAL                        —
PCNFENTXML     NUMNOTA NUMBER(10,0) Gravar o número da nota que está dando entrada\tGravar o número da nota que está dando entrada            OPERACIONAL                        —
PCNFENTXML       SERIE  VARCHAR2(3)                           Gravar a série da nota de entrada\tGravar a série da nota de entrada            OPERACIONAL                        —
PCNFENTXML   DTEMISSAO         DATE       Gravar a data de emissão da nota de entrada\tGravar a data de emissão da nota de entrada            OPERACIONAL                        —
PCNFENTXML    DADOSXML         CLOB                                                 Gravar os dados do XML\tGravar os dados do XML            OPERACIONAL                        —
PCNFENTXML NUMTRANSENT NUMBER(10,0)                                                     Gravar o NUMTRANSENT\tGravar o NUMTRANSENT            OPERACIONAL                        —
PCNFENTXML        DATA         DATE                               Gravar a Data de entrada do XML\tGravar a Data de entrada do XML            OPERACIONAL                        —
PCNFENTXML     CODFUNC NUMBER(10,0)                   Gravar o Cód. Func que fez a operação\tGravar o Cód. Func que fez a operação            OPERACIONAL                        —
PCNFENTXML    CHAVENFE VARCHAR2(44)                                                                                      Chave NFe            OPERACIONAL                        —
PCNFENTXML   CODFORNEC  NUMBER(7,0)                                                                           Código do fornecedor            OPERACIONAL                        —
PCNFENTXML LOG_PROCESS         CLOB                                                    Log dos possíveis motivos da não importação            OPERACIONAL                        —
PCNFENTXML    SITUACAO  VARCHAR2(1)                                                              Situação da importação automatica            OPERACIONAL                        —
PCNFENTXML       ORDEM  NUMBER(4,0)                                                                            Ordem da importação            OPERACIONAL                        —
PCNFENTXML  DTCADASTRO         DATE                                                                        Data de inclusão do XML            OPERACIONAL                        —
PCNFENTXML  TENTATIVAS  NUMBER(5,0)                                                           Número de tentaivas de processamento            OPERACIONAL                        —
PCNFENTXML  NATOPERNFE VARCHAR2(60)                                                                           Natureza da operação            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*