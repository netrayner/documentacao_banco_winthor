# 📊 Tabela: PCAGENDADORTAREFA

### Estrutura de Colunas e Restrições

           Tabela             Coluna  Tipo/Tamanho                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAGENDADORTAREFA CODAGENDADORTAREFA  NUMBER(22,0)        Chave de identificação da tabela    CHAVE PRIMÁRIA (PK)                        —
PCAGENDADORTAREFA           ARTEFATO VARCHAR2(254) Localização do artefato a ser executado            OPERACIONAL                        —
PCAGENDADORTAREFA          CODMODULO  NUMBER(10,0)  Código do módulo referente ao artefato            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*