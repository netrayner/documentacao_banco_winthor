# 📊 Tabela: PCLOGFATECF

### Estrutura de Colunas e Restrições

     Tabela               Coluna Tipo/Tamanho                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGFATECF               CODIGO  NUMBER(8,0)                           Chave primária.            OPERACIONAL                        —
PCLOGFATECF                 DATA         DATE                              Data do log.            OPERACIONAL                        —
PCLOGFATECF            NUMPEDECF NUMBER(10,0)                         Número do pedido.            OPERACIONAL                        —
PCLOGFATECF              NUMORCA NUMBER(10,0)                      Número do orçamento.            OPERACIONAL                        —
PCLOGFATECF             NUMCAIXA  NUMBER(4,0)                          Número do caixa.            OPERACIONAL                        —
PCLOGFATECF              NUMVALE NUMBER(10,0)                           Número do vale.            OPERACIONAL                        —
PCLOGFATECF        NUMSERIEEQUIP VARCHAR2(30)                    Serial do equipamento.            OPERACIONAL                        —
PCLOGFATECF            CODFUNCCX  NUMBER(8,0)                       Código do vendedor.            OPERACIONAL                        —
PCLOGFATECF               VERSAO VARCHAR2(40)                    Versão do faturamento.            OPERACIONAL                        —
PCLOGFATECF            CODROTINA  NUMBER(5,0)              Código da rotina que vendeu.            OPERACIONAL                        —
PCLOGFATECF               TABELA VARCHAR2(30)                       Tabela em inclusão.            OPERACIONAL                        —
PCLOGFATECF FINALIZADOCOMSUCESSO  VARCHAR2(1) Status do item importado pelo faturamento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*