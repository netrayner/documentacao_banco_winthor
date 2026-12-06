# 📊 Tabela: PCPERFILVEICULO

### Estrutura de Colunas e Restrições

         Tabela           Coluna Tipo/Tamanho            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPERFILVEICULO CODPERFILVEICULO  NUMBER(3,0)    Código do perfil do veículo    CHAVE PRIMÁRIA (PK)                        —
PCPERFILVEICULO DSCPERFILVEICULO VARCHAR2(60) Descrição do perfil do veículo            OPERACIONAL                        —
PCPERFILVEICULO        QTDMINIMA  NUMBER(6,0)              Quantidade Miníma            OPERACIONAL                        —
PCPERFILVEICULO        QTDMAXIMA  NUMBER(6,0)              Quantidade Máxima            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*