# 📊 Tabela: PCSNGPCPRESCRITOR

### Estrutura de Colunas e Restrições

           Tabela       Coluna  Tipo/Tamanho                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSNGPCPRESCRITOR TIPOCONSPROF   VARCHAR2(6)           Conselho Profissional do Prescritor    CHAVE PRIMÁRIA (PK)                        —
PCSNGPCPRESCRITOR   NUMREGPROF  VARCHAR2(30) Número do Registro Profissional do Prescritor    CHAVE PRIMÁRIA (PK)                        —
PCSNGPCPRESCRITOR   UFCONSPROF   VARCHAR2(2)           UF Conselho Profissional Prescritor            OPERACIONAL                        —
PCSNGPCPRESCRITOR NOMEPRESCRIT VARCHAR2(100)                               Nome Prescritor            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*