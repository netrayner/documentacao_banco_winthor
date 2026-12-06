# 📊 Tabela: PCCAPALOTE

### Estrutura de Colunas e Restrições

    Tabela           Coluna Tipo/Tamanho           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCAPALOTE      CODCAPALOTE NUMBER(10,0)   NUMERO SEQUENCIAL CAPA LOTE    CHAVE PRIMÁRIA (PK)                        —
PCCAPALOTE      AMBIENTECLE  VARCHAR2(1)         AMBIENTE CAPA DE LOTE            OPERACIONAL                        —
PCCAPALOTE      SITUACAOCLE NUMBER(10,0)         SITUACAO CAPA DE LOTE            OPERACIONAL                        —
PCCAPALOTE          NUMVIAS NUMBER(10,0)      NUMERO DE VIAS IMPRESSAS            OPERACIONAL                        —
PCCAPALOTE         CHAVECLE VARCHAR2(14)            CHAVE CAPA DE LOTE            OPERACIONAL                        —
PCCAPALOTE        CODFILIAL  VARCHAR2(2)              CODIGO DA FILIAL            OPERACIONAL                        —
PCCAPALOTE MODALIDADETRANSP  VARCHAR2(2)      MODALIDADE DE TRANSPORTE            OPERACIONAL                        —
PCCAPALOTE         UFORIGEM  VARCHAR2(2)  UF DE ORIGEM DA CAPA DE LOTE            OPERACIONAL                        —
PCCAPALOTE        UFDESTINO  VARCHAR2(2) UF DE DESTINO DA CAPA DE LOTE            OPERACIONAL                        —
PCCAPALOTE          DATACLE         DATE             DATA CAPA DE LOTE            OPERACIONAL                        —
PCCAPALOTE     PLACAVEICULO  VARCHAR2(8)              PLACA DO VEICULO            OPERACIONAL                        —
PCCAPALOTE   UFPLACAVEICULO  VARCHAR2(2)        UF DA PLACA DO VEICULO            OPERACIONAL                        —
PCCAPALOTE    PLACACARRETA1  VARCHAR2(8)            PLACA DA CARRETA 1            OPERACIONAL                        —
PCCAPALOTE  UFPLACACARRETA1  VARCHAR2(2)      UF DA PLACA DA CARRETA 1            OPERACIONAL                        —
PCCAPALOTE    PLACACARRETA2  VARCHAR2(8)            PLACA DA CARRETA 2            OPERACIONAL                        —
PCCAPALOTE  UFPLACACARRETA2  VARCHAR2(2)         UF PLACA DA CARRETA 2            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*