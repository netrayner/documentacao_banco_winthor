# 📊 Tabela: PCENTREGA

### Estrutura de Colunas e Restrições

   Tabela             Coluna Tipo/Tamanho         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCENTREGA          CODENDENT  NUMBER(6,0) Código Endereço de Entrega.    CHAVE PRIMÁRIA (PK)                        —
PCENTREGA           CODPRACA  NUMBER(4,0)               Código praça.            OPERACIONAL                        —
PCENTREGA             CODCLI  NUMBER(6,0)             Código cliente.            OPERACIONAL                        —
PCENTREGA       LOCALENTREGA VARCHAR2(60)              Local entrega.            OPERACIONAL                        —
PCENTREGA         ENDENTREGA VARCHAR2(60)           Endereço entrega.            OPERACIONAL                        —
PCENTREGA      BAIRROENTREGA VARCHAR2(40)             Bairro entrega.            OPERACIONAL                        —
PCENTREGA        MUNIENTREGA VARCHAR2(20)             Cidade entrega.            OPERACIONAL                        —
PCENTREGA         ESTENTREGA  VARCHAR2(2)             Estado entrega.            OPERACIONAL                        —
PCENTREGA      NUMEROENTREGA  VARCHAR2(6)           Número da Entrega            OPERACIONAL                        —
PCENTREGA COMPLEMENTOENTREGA VARCHAR2(80)         Complemento Entrega            OPERACIONAL                        —
PCENTREGA         CEPENTREGA  VARCHAR2(9)  CEP do Endereço de Entrega            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*