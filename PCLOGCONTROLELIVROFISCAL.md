# 📊 Tabela: PCLOGCONTROLELIVROFISCAL

### Estrutura de Colunas e Restrições

                  Tabela         Coluna  Tipo/Tamanho                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGCONTROLELIVROFISCAL         CODLOG   NUMBER(6,0)                                   Código do Log.    CHAVE PRIMÁRIA (PK)                        —
PCLOGCONTROLELIVROFISCAL           DATA          DATE                          Data de geração do log.            OPERACIONAL                        —
PCLOGCONTROLELIVROFISCAL      CODFILIAL   VARCHAR2(2)                                Código da filial.            OPERACIONAL                        —
PCLOGCONTROLELIVROFISCAL            MES   NUMBER(2,0)                             Mês de encerramento.            OPERACIONAL                        —
PCLOGCONTROLELIVROFISCAL            ANO   NUMBER(4,0)                             Ano de encerramento.            OPERACIONAL                        —
PCLOGCONTROLELIVROFISCAL        CODFUNC   NUMBER(8,0)                 Cód.Funcionario que gerou o Log.            OPERACIONAL                        —
PCLOGCONTROLELIVROFISCAL       TERMINAL VARCHAR2(200)                            Terminal de execução.            OPERACIONAL                        —
PCLOGCONTROLELIVROFISCAL STATUSCONTROLE   VARCHAR2(1) Status do Controle (E ¿ Encerrado/A ¿ Abertura).            OPERACIONAL                        —
PCLOGCONTROLELIVROFISCAL           DIAS  VARCHAR2(15)                          Gravar dias encerrados.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*