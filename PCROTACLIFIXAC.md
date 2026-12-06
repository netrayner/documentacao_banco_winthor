# 📊 Tabela: PCROTACLIFIXAC

### Estrutura de Colunas e Restrições

        Tabela          Coluna Tipo/Tamanho                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCROTACLIFIXAC     CODROTAFIXA  NUMBER(8,0)             Código rota faixa de visitas            OPERACIONAL                        —
PCROTACLIFIXAC       DESCRICAO VARCHAR2(80)      Descrição da rota faixa de clientes            OPERACIONAL                        —
PCROTACLIFIXAC         CODUSUR  NUMBER(8,0)                        RCA da rota faixa            OPERACIONAL                        —
PCROTACLIFIXAC        DTINICIO         DATE          Data início da vigência da rota            OPERACIONAL                        —
PCROTACLIFIXAC         DTFINAL         DATE           Data final da vigência da rota            OPERACIONAL                        —
PCROTACLIFIXAC      DTEXCLUSAO         DATE                            Data exclusão            OPERACIONAL                        —
PCROTACLIFIXAC CODFUNCEXCLUSAO  NUMBER(8,0) Código do funcionário que excluiu a rota            OPERACIONAL                        —
PCROTACLIFIXAC      DTMXSALTER         DATE                                      Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*