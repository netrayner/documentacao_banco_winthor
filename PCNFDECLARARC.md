# 📊 Tabela: PCNFDECLARARC

### Estrutura de Colunas e Restrições

       Tabela         Coluna Tipo/Tamanho                                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCNFDECLARARC             IE  VARCHAR2(9)                                                 Inscrição estadual.            OPERACIONAL                        —
PCNFDECLARARC            MES  NUMBER(2,0)                              Mês referente a apresentação do danfe.            OPERACIONAL                        —
PCNFDECLARARC            ANO  NUMBER(4,0)                              Ano referente a apresentação do danfe.            OPERACIONAL                        —
PCNFDECLARARC       NUMORDEM  NUMBER(6,0)                                             Ordem da nota na lista.            OPERACIONAL                        —
PCNFDECLARARC          CHAVE VARCHAR2(44)                                                         Chave NF-e.            OPERACIONAL                        —
PCNFDECLARARC    CODREGISTRO  NUMBER(6,0)                                    Codigo único para cada registro.    CHAVE PRIMÁRIA (PK)                        —
PCNFDECLARARC DATAIMPORTACAO         DATE                                        Data da geração do registro.            OPERACIONAL                        —
PCNFDECLARARC      CODFILIAL  VARCHAR2(2)                                                   Código da filial.            OPERACIONAL                        —
PCNFDECLARARC         ORIGEM  VARCHAR2(1) Origem do registro, se veio do XML ou se foi incluído pelo usuário.            OPERACIONAL                        —
PCNFDECLARARC   DTIMPORTACAO         DATE                                       Data de inclusão do registro.            OPERACIONAL                        —
PCNFDECLARARC    RECONHECENF  VARCHAR2(1)                                    Reconhecimento da Nfe importada.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*