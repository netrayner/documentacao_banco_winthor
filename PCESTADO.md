# 📊 Tabela: PCESTADO

### Estrutura de Colunas e Restrições

  Tabela                 Coluna Tipo/Tamanho                                                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCESTADO                     UF  VARCHAR2(2)                                                                         Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCESTADO                 ESTADO VARCHAR2(15)                                                                         Sem descrição            OPERACIONAL                        —
PCESTADO                 CODIGO  VARCHAR2(2)                                                              Código da UF.             OPERACIONAL                        —
PCESTADO          IESUBSTTRIBUT VARCHAR2(20)                                                                         Sem descrição            OPERACIONAL                        —
PCESTADO                CODIBGE NUMBER(10,0)                                                                         Sem descrição            OPERACIONAL                        —
PCESTADO                CODPAIS  NUMBER(4,0)                                                                         Sem descrição            OPERACIONAL                        —
PCESTADO     CALCVLCONTABILNFCF  VARCHAR2(1)  Indica se gera notas de cupom fiscal com valores zerados no livro fiscal.             OPERACIONAL                        —
PCESTADO   CODFORNECGERACAOGNRE  NUMBER(6,0)                                      Indica o código do fornecedor da GNRE.            OPERACIONAL                        —
PCESTADO   CODFORNECGERACAOFECP  NUMBER(6,0) Indica o código do fornecedor do FECP ¿ Fundo Estadual de Combate a Pobreza            OPERACIONAL                        —
PCESTADO CODFORNECGERACAOFUNCEP  NUMBER(6,0)                                        Código Fornecedor geração do FUNCEP.            OPERACIONAL                        —
PCESTADO            CODESTADUAL  NUMBER(6,0)                                                            Código estadual.            OPERACIONAL                        —
PCESTADO             DTMXSALTER         DATE                                                                         Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*