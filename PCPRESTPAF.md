# 📊 Tabela: PCPRESTPAF

### Estrutura de Colunas e Restrições

    Tabela         Coluna  Tipo/Tamanho                                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRESTPAF      DTEMISSAO          DATE                                               Data do pagamento    CHAVE PRIMÁRIA (PK)                        —
PCPRESTPAF      CODFILIAL   VARCHAR2(4)                                                Código da filial            OPERACIONAL                        —
PCPRESTPAF       NUMCAIXA   NUMBER(4,0)                                                 Número do caixa    CHAVE PRIMÁRIA (PK)                        —
PCPRESTPAF NUMCAIXAFISCAL   NUMBER(4,0)                                          Número do caixa fiscal            OPERACIONAL                        —
PCPRESTPAF  NUMSERIEEQUIP  VARCHAR2(30)                                          Número de série do ECF            OPERACIONAL                        —
PCPRESTPAF         CODCOB   VARCHAR2(4)                                              Código da cobrança    CHAVE PRIMÁRIA (PK)                        —
PCPRESTPAF          VALOR  NUMBER(12,2)                                              Valor do pagamento            OPERACIONAL                        —
PCPRESTPAF        TIPODOC   NUMBER(1,0) Tipo do documento do PAF (1 - ECF/ 2 - Comp Não Fiscal/ 3 - NF)    CHAVE PRIMÁRIA (PK)                        —
PCPRESTPAF         MD5PAF VARCHAR2(200)                               Assinatura MD5 do registro do PAF            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*