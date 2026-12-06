# 📊 Tabela: PCPRECOCESTAC

### Estrutura de Colunas e Restrições

       Tabela               Coluna  Tipo/Tamanho                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRECOCESTAC        CODPRECOCESTA  NUMBER(22,0)                  Indica o código do preço da cesta.    CHAVE PRIMÁRIA (PK)                        —
PCPRECOCESTAC          CODPRODACAB   NUMBER(6,0)                 Indica o código do produto acabado.            OPERACIONAL                        —
PCPRECOCESTAC            CODFILIAL   VARCHAR2(2)                    Indica o código da filial venda.            OPERACIONAL                        —
PCPRECOCESTAC            NUMREGIAO   NUMBER(4,0)                          Indica o número da região.            OPERACIONAL                        —
PCPRECOCESTAC             CODPLPAG   NUMBER(4,0)              Indica o código do plano de pagamento.            OPERACIONAL                        —
PCPRECOCESTAC             DTINICIO          DATE                Indica a data de início de vigência.            OPERACIONAL                        —
PCPRECOCESTAC                DTFIM          DATE                     Inica a data final de vigência.            OPERACIONAL                        —
PCPRECOCESTAC           DTEXCLUSAO          DATE            Indica o data de exclusão do preço fixo.            OPERACIONAL                        —
PCPRECOCESTAC      CODFUNCEXCLUSAO   NUMBER(8,0)      Indica o funcionário que excluiu o preço fixo.            OPERACIONAL                        —
PCPRECOCESTAC               CODCLI   NUMBER(6,0)                   Indica o código do cliente venda.            OPERACIONAL                        —
PCPRECOCESTAC UTILIZAPRECOFIXOREDE   VARCHAR2(1)  Indica se utiliza preço fixo na rede de clientes?.            OPERACIONAL                        —
PCPRECOCESTAC      CODFUNCCADASTRO   NUMBER(8,0)         Indica o funcionário que realizou cadastro.            OPERACIONAL                        —
PCPRECOCESTAC           DTCADASTRO          DATE                          Indica a data de cadastro.            OPERACIONAL                        —
PCPRECOCESTAC      CODFUNCULTALTER   NUMBER(8,0) Indica o funcionário que realizou última alteração.            OPERACIONAL                        —
PCPRECOCESTAC           DTULTALTER          DATE                  Indica a data da última alteração.            OPERACIONAL                        —
PCPRECOCESTAC             NUMVERBA   NUMBER(8,0)                  Nr. da verba atribuída a campanha.            OPERACIONAL                        —
PCPRECOCESTAC       PERCCUSTFORNEC  NUMBER(12,4)                Percentual custeado pelo fornecedor.            OPERACIONAL                        —
PCPRECOCESTAC       DTOFERTAINICIO          DATE                              Data inicial da oferta            OPERACIONAL                        —
PCPRECOCESTAC        DTOFERTAFINAL          DATE                                Data final da oferta            OPERACIONAL                        —
PCPRECOCESTAC           OBSERVACAO VARCHAR2(100)          Observações da política de preço de cesta.            OPERACIONAL                        —
PCPRECOCESTAC            DTALTERC5  TIMESTAMP(6)                       Data de alteração do registro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*