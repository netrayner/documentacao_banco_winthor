# 📊 Tabela: PCCONDICAOVENDA

### Estrutura de Colunas e Restrições

         Tabela            Coluna Tipo/Tamanho                                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONDICAOVENDA  CODCONDICAOVENDA  NUMBER(6,0)                                                      Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCONDICAOVENDA         DESCRICAO VARCHAR2(80)                                                      Sem descrição            OPERACIONAL                        —
PCCONDICAOVENDA    DTVALIDINICIAL         DATE Data inicial do periódo de vigência da condição de venda            OPERACIONAL                        —
PCCONDICAOVENDA      DTVALIDFINAL         DATE   Data final do periódo de vigência da condição de venda            OPERACIONAL                        —
PCCONDICAOVENDA     TIPODESCBONIF  VARCHAR2(1)                        Tipo de desconto para Bonificação            OPERACIONAL                        —
PCCONDICAOVENDA   TIPOVALORMINIMO  VARCHAR2(1)                      Tipo de valor mínino para o período            OPERACIONAL                        —
PCCONDICAOVENDA    VALORMINIMOPED NUMBER(15,2)                                   Valor mínimo do pedido            OPERACIONAL                        —
PCCONDICAOVENDA  CONDICAOINTEGRAD  VARCHAR2(1)                                  Condição da integradora            OPERACIONAL                        —
PCCONDICAOVENDA TIPOPRAZOINTEGRAD  VARCHAR2(1)                             Tipo de prazo da integradora            OPERACIONAL                        —
PCCONDICAOVENDA     PRAZOINTEGRAD  NUMBER(3,0)                                     Prazo da integradora            OPERACIONAL                        —
PCCONDICAOVENDA  CODPRAZOINTEGRAD VARCHAR2(20)                                             Código Prazo            OPERACIONAL                        —
PCCONDICAOVENDA         TIPOPLPAG  NUMBER(1,0)                               Tipo de Plano de Pagamento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*