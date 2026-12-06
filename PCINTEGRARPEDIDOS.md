# 📊 Tabela: PCINTEGRARPEDIDOS

### Estrutura de Colunas e Restrições

           Tabela           Coluna Tipo/Tamanho     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINTEGRARPEDIDOS      INTEGRADORA  NUMBER(6,0) O código da integração.            OPERACIONAL                        —
PCINTEGRARPEDIDOS STATUSINTEGRACAO VARCHAR2(30)      O status do pedido            OPERACIONAL                        —
PCINTEGRARPEDIDOS    CODREFERENCIA VARCHAR2(10) O código da referência.            OPERACIONAL                        —
PCINTEGRARPEDIDOS           NUMPED NUMBER(10,0)        Número do Pedido    CHAVE PRIMÁRIA (PK)                        —

---
*Documentação gerada automaticamente.*