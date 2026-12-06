# 📊 Tabela: PCPERFILEXPEDIENTES

### Estrutura de Colunas e Restrições

             Tabela      Coluna Tipo/Tamanho                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPERFILEXPEDIENTES          ID NUMBER(10,0)          Identificador do expediente    CHAVE PRIMÁRIA (PK)                        —
PCPERFILEXPEDIENTES    PERFILID NUMBER(10,0) Identificador com os dados do Perfil CHAVE ESTRANGEIRA (FK)                   PCPERFIL
PCPERFILEXPEDIENTES HORAINICIAL         DATE           Hora inicial do expediente            OPERACIONAL                        —
PCPERFILEXPEDIENTES   HORAFINAL         DATE             Hora final do expediente            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*