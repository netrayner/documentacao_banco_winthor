# 📊 Tabela: PCDESCONTOFIDELIDADE

### Estrutura de Colunas e Restrições

              Tabela            Coluna Tipo/Tamanho                                                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDESCONTOFIDELIDADE     CODFIDELIDADE  NUMBER(6,0)                                           Código sequencial do cadastro.    CHAVE PRIMÁRIA (PK)                        —
PCDESCONTOFIDELIDADE           CODPROD  NUMBER(6,0)                                                       Código do produto.            OPERACIONAL                        —
PCDESCONTOFIDELIDADE          CODSECAO  NUMBER(6,0)                                                          Código da seção            OPERACIONAL                        —
PCDESCONTOFIDELIDADE           CODEPTO  NUMBER(6,0)                                                  Código do departamento.            OPERACIONAL                        —
PCDESCONTOFIDELIDADE      CODCATEGORIA  NUMBER(6,0)                                                     Código da categoria.            OPERACIONAL                        —
PCDESCONTOFIDELIDADE   CODSUBCATEGORIA  NUMBER(6,0)                                                  Código da subcategoria.            OPERACIONAL                        —
PCDESCONTOFIDELIDADE         CODFORNEC  NUMBER(6,0)                                                    Código do fornecedor.            OPERACIONAL                        —
PCDESCONTOFIDELIDADE            CODCLI  NUMBER(6,0)                                                       Código do cliente.            OPERACIONAL                        —
PCDESCONTOFIDELIDADE    CODCLICONVENIO  NUMBER(6,0)                                                      Código do convenio.            OPERACIONAL                        —
PCDESCONTOFIDELIDADE           CODUSUR  NUMBER(4,0)                                                      Código do vendedor.            OPERACIONAL                        —
PCDESCONTOFIDELIDADE        VLDESCONTO NUMBER(10,4)                                                       Valor do desconto.            OPERACIONAL                        —
PCDESCONTOFIDELIDADE      PERCDESCONTO NUMBER(10,2)                                                  Percentual de desconto.            OPERACIONAL                        —
PCDESCONTOFIDELIDADE         DTINICIAL         DATE                                  Data inicial da vigência da fidelidade.            OPERACIONAL                        —
PCDESCONTOFIDELIDADE           DTFINAL         DATE                                    Data final da vigência da fidelidade.            OPERACIONAL                        —
PCDESCONTOFIDELIDADE APLICARAUTOMATICO  VARCHAR2(1)                                        Aplicar desconto automaticamente.            OPERACIONAL                        —
PCDESCONTOFIDELIDADE       FISCALCAIXA  VARCHAR2(1)                       Somente o fiscal de caixa pode aplicar o desconto.            OPERACIONAL                        —
PCDESCONTOFIDELIDADE         CODFILIAL  VARCHAR2(2)                                                        Código da filial.            OPERACIONAL                        —
PCDESCONTOFIDELIDADE        DTEXCLUSAO         DATE                                                         Data de exclusão            OPERACIONAL                        —
PCDESCONTOFIDELIDADE   CODFUNCEXCLUSAO  NUMBER(4,0)                                        Código do funcionário que excluiu            OPERACIONAL                        —
PCDESCONTOFIDELIDADE            CODSEC  NUMBER(6,0)                                                             Código seção            OPERACIONAL                        —
PCDESCONTOFIDELIDADE         DTALTERC5 TIMESTAMP(6) Coluna de identifição de alteração para integracao com PDV Supermercados            OPERACIONAL                        —
PCDESCONTOFIDELIDADE      PERCCASHBACK  NUMBER(5,3)            Percentual de cashback da campanha de desconto de fidelidade.            OPERACIONAL                        —
PCDESCONTOFIDELIDADE     PRECOCASHBACK NUMBER(18,6)                           Preço do produto em campanha que gera cashback            OPERACIONAL                        —
PCDESCONTOFIDELIDADE       CODPARCEIRO  NUMBER(6,0)                                                       Código do parceiro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*