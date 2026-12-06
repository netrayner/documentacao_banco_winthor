# 📊 Tabela: PCSUPPLIFILIAL

### Estrutura de Colunas e Restrições

        Tabela              Coluna  Tipo/Tamanho         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSUPPLIFILIAL       CODIGOEMPRESA   VARCHAR2(2)           Código da empresa            OPERACIONAL                        —
PCSUPPLIFILIAL        CODIGOFILIAL   VARCHAR2(4)     Código da filial D+Cred            OPERACIONAL                        —
PCSUPPLIFILIAL CODIGOFILIALWINTHOR   VARCHAR2(2) Código da filial do Winthor            OPERACIONAL                        —
PCSUPPLIFILIAL   CODIGOFUNCIONARIO  VARCHAR2(22)       Código do funcionário            OPERACIONAL                        —
PCSUPPLIFILIAL          CODIGOLOJA   VARCHAR2(4)              Código da loja            OPERACIONAL                        —
PCSUPPLIFILIAL       DIRETORIOSFTP VARCHAR2(100)           Diretório do SFTP            OPERACIONAL                        —
PCSUPPLIFILIAL                  ID  NUMBER(22,0)             Chave da tabela    CHAVE PRIMÁRIA (PK)                        —

---
*Documentação gerada automaticamente.*