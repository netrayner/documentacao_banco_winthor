# 📊 Tabela: PCZONASENTREGA

### Estrutura de Colunas e Restrições

        Tabela                 Coluna Tipo/Tamanho                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCZONASENTREGA         CODZONAENTREGA  NUMBER(3,0)                Código da Zona de Entrega    CHAVE PRIMÁRIA (PK)                        —
PCZONASENTREGA         DSCZONAENTREGA VARCHAR2(60)             Descrição da Zona de Entrega            OPERACIONAL                        —
PCZONASENTREGA PERCAUMENTOVLCALCULADO  NUMBER(7,4) Percentual do Aumento do Valor Calculado            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*