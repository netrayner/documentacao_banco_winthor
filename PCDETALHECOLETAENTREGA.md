# 📊 Tabela: PCDETALHECOLETAENTREGA

### Estrutura de Colunas e Restrições

                Tabela               Coluna Tipo/Tamanho        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDETALHECOLETAENTREGA               CGCENT VARCHAR2(20)  Descricao coluna CGCENT\t            OPERACIONAL                        —
PCDETALHECOLETAENTREGA               CODCLI NUMBER(10,0)        Codigo de cliente\t            OPERACIONAL                        —
PCDETALHECOLETAENTREGA         DTINTEGRACAO         DATE       Data da integração\t            OPERACIONAL                        —
PCDETALHECOLETAENTREGA               STATUS  VARCHAR2(2)     Status da integração\t            OPERACIONAL                        —
PCDETALHECOLETAENTREGA              NUMNOTA NUMBER(10,0)             Numero da nota            OPERACIONAL                        —
PCDETALHECOLETAENTREGA         NUMTRANSACAO NUMBER(10,0)      Numero da transação\t            OPERACIONAL                        —
PCDETALHECOLETAENTREGA                 TIPO VARCHAR2(40)       Tipo de integração\t            OPERACIONAL                        —
PCDETALHECOLETAENTREGA               NUMCAR NUMBER(10,0)   Numero do carregamento\t            OPERACIONAL                        —
PCDETALHECOLETAENTREGA IDEXTERNO_INTEGRACAO VARCHAR2(40) ID externo da integração\t            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*