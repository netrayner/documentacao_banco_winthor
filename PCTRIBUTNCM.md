# 📊 Tabela: PCTRIBUTNCM

### Estrutura de Colunas e Restrições

     Tabela          Coluna  Tipo/Tamanho                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCTRIBUTNCM             NCM  VARCHAR2(15)                   Nomeclatura comum Mercosul    CHAVE PRIMÁRIA (PK)                        —
PCTRIBUTNCM       DESCRICAO  VARCHAR2(60)                                    Descrição            OPERACIONAL                        —
PCTRIBUTNCM    PERCIPIVENDA NUMBER(22,10) % de IPI (imposto produtos industrializados)            OPERACIONAL                        —
PCTRIBUTNCM      PASSELIVRE   VARCHAR2(1)                                  Passe Livre            OPERACIONAL                        —
PCTRIBUTNCM  CODPASSEFISCAL  NUMBER(22,8)                          Código passe fiscal            OPERACIONAL                        —
PCTRIBUTNCM VLPAUTAIPIVENDA NUMBER(22,18)                  Valor Pauta de IPI na venda            OPERACIONAL                        —
PCTRIBUTNCM VLIPIPORKGVENDA NUMBER(22,18)                        Valor de IPI por Kilo            OPERACIONAL                        —
PCTRIBUTNCM      CODPRODDNF  NUMBER(22,3)                         Código produto (DNF)            OPERACIONAL                        —
PCTRIBUTNCM       CAPVOLDNF  NUMBER(22,5)                      capacidade Volume (DNF)            OPERACIONAL                        —
PCTRIBUTNCM    FATORCONVDNF NUMBER(22,18)                     Fator de conversão (DNF)            OPERACIONAL                        —
PCTRIBUTNCM           CODST   NUMBER(4,0)               Código da situação tributária.            OPERACIONAL                        —
PCTRIBUTNCM          CODICM   NUMBER(8,4)                                    %ICMSCMV.            OPERACIONAL                        —
PCTRIBUTNCM       CODICMTAB   NUMBER(8,4)                            %ICMS Antecipado.            OPERACIONAL                        —
PCTRIBUTNCM     PERCBASERED   NUMBER(8,4)                           % base de redução.            OPERACIONAL                        —
PCTRIBUTNCM    PERDESCCUSTO   NUMBER(8,4)                            % Desconto Custo.            OPERACIONAL                        —
PCTRIBUTNCM          IVATAB   NUMBER(8,4)                                       % IVA.            OPERACIONAL                        —
PCTRIBUTNCM    ALIQICMS1TAB   NUMBER(8,4)                             % Aliq. Interna.            OPERACIONAL                        —
PCTRIBUTNCM    ALIQICMS2TAB   NUMBER(8,4)                             % Aliq. Externa.            OPERACIONAL                        —
PCTRIBUTNCM       SITTRIBUT   VARCHAR2(2)                         Situação Tributária.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*