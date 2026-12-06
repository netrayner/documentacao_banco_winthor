# 📊 Tabela: PCMOVLOJA

### Estrutura de Colunas e Restrições

   Tabela              Coluna Tipo/Tamanho                                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOVLOJA          CODMOVLOJA  NUMBER(6,0)                                               Código sequencial    CHAVE PRIMÁRIA (PK)                        —
PCMOVLOJA           CODFILIAL  VARCHAR2(2)                                                Código da filial            OPERACIONAL                        —
PCMOVLOJA                TIPO  VARCHAR2(1)                     Tipo do movimento: Requisição ou Inventário            OPERACIONAL                        —
PCMOVLOJA          DTCADASTRO         DATE                                                Data de cadastro            OPERACIONAL                        —
PCMOVLOJA             DTBAIXA         DATE                                   Data de baixa da movimentação            OPERACIONAL                        —
PCMOVLOJA           CODFUNCAD  NUMBER(8,0)                               Código do funcionário do cadastro            OPERACIONAL                        —
PCMOVLOJA     CODFUNEXPEDICAO  NUMBER(8,0)                Código do funcionário de reposição da mercadoria            OPERACIONAL                        —
PCMOVLOJA         CODFUNBAIXA  NUMBER(8,0)                                  Código do funcionário da baixa            OPERACIONAL                        —
PCMOVLOJA           CODROTINA  NUMBER(6,0)                                    Código da rotina de cadastro            OPERACIONAL                        —
PCMOVLOJA      CODMOVLOJAORIG  NUMBER(6,0)                                  Código da movimentação da loja            OPERACIONAL                        —
PCMOVLOJA          TIPOCANCEL  VARCHAR2(1)                                            Tipo de cancelamento            OPERACIONAL                        —
PCMOVLOJA  LOCALABASTECIMENTO  VARCHAR2(1) Local de Abastecimento (gondola ou area de retirada do produto)            OPERACIONAL                        —
PCMOVLOJA CODLOCALARMAZENAGEM NUMBER(10,0)                                  Código do local de armazenagem            OPERACIONAL                        —
PCMOVLOJA              CODIMP NUMBER(10,0)                                            Codigo da impressora            OPERACIONAL                        —
PCMOVLOJA          CODFUNCIMP NUMBER(10,0)                              Codigo do Funcionario que imprimiu            OPERACIONAL                        —
PCMOVLOJA       DTPRIMEIRAIMP         DATE                                      Data da primeira impressão            OPERACIONAL                        —
PCMOVLOJA         DTULTIMAIMP         DATE                                        Data da ultima impressão            OPERACIONAL                        —
PCMOVLOJA          NUMVIASIMP NUMBER(10,0)                                        Numero de vias impressas            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*