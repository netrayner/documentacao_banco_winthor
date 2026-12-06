# 📊 Tabela: PCTIPOVERBA

### Estrutura de Colunas e Restrições

     Tabela        Coluna Tipo/Tamanho                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCTIPOVERBA        CODIGO NUMBER(10,0)   Indica o cCódigo do tipo da conta.    CHAVE PRIMÁRIA (PK)                        —
PCTIPOVERBA     DESCRICAO VARCHAR2(60) Indica a descrição do tipo da verba.            OPERACIONAL                        —
PCTIPOVERBA      CODCONTA NUMBER(10,0)  Indica o código da conta gerencial.            OPERACIONAL                        —
PCTIPOVERBA   EMERCADORIA  VARCHAR2(1)            Indica o tipo mercadoria.            OPERACIONAL                        —
PCTIPOVERBA     EDINHEIRO  VARCHAR2(1)              Indica o tipo dinheiro.            OPERACIONAL                        —
PCTIPOVERBA     EDESCONTO  VARCHAR2(1)              Indica o tipo desconto.            OPERACIONAL                        —
PCTIPOVERBA     ECONTRATO  VARCHAR2(1)              Indica o tipo contrato.            OPERACIONAL                        —
PCTIPOVERBA EREBAIXACUSTO  VARCHAR2(1)        Indica se e rebaixa de custo.            OPERACIONAL                        —
PCTIPOVERBA         ATIVO  VARCHAR2(1)                Indica se esta ativo.            OPERACIONAL                        —
PCTIPOVERBA    DTEXCLUSAO         DATE           Indica a data de exclusão.            OPERACIONAL                        —
PCTIPOVERBA     EAPURACAO  VARCHAR2(1)  Indica se a verba utiliza apuração.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*