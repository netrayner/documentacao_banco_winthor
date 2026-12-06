# 📊 Tabela: PCLOGCOMISSAO

### Estrutura de Colunas e Restrições

       Tabela                Coluna  Tipo/Tamanho              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGCOMISSAO                  DATA          DATE               Data do Fechamento            OPERACIONAL                        —
PCLOGCOMISSAO               CODFUNC   NUMBER(8,0)            Código do Funcionário            OPERACIONAL                        —
PCLOGCOMISSAO             CODROTINA   NUMBER(6,0)                 Código da Rotina            OPERACIONAL                        —
PCLOGCOMISSAO               PERIODO  VARCHAR2(30)            Período de fechamento            OPERACIONAL                        —
PCLOGCOMISSAO             CODSUPERV  VARCHAR2(30)             Código do Supervisor            OPERACIONAL                        —
PCLOGCOMISSAO                CODRCA  VARCHAR2(30)                    Código do RCA            OPERACIONAL                        —
PCLOGCOMISSAO           OBSERVACOES VARCHAR2(100)                      Observações            OPERACIONAL                        —
PCLOGCOMISSAO              PROGRAMA  VARCHAR2(64)            Descrição do Programa            OPERACIONAL                        —
PCLOGCOMISSAO CALCCOMISSAOITEMVENDA   VARCHAR2(1)     Comissão calculada nos itens            OPERACIONAL                        —
PCLOGCOMISSAO   CALCCOMISSAORATEADA   VARCHAR2(1) Comissão reateada RCA / Operador            OPERACIONAL                        —
PCLOGCOMISSAO            DATAINICIO          DATE    Início do Período de apuração            OPERACIONAL                        —
PCLOGCOMISSAO               DATAFIM          DATE     Final do Período de apuração            OPERACIONAL                        —
PCLOGCOMISSAO          VERSAOROTINA  VARCHAR2(30)                 Versão da Rotina            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*