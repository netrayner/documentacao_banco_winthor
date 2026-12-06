# 📊 Tabela: PCLOGCONEXAO

### Estrutura de Colunas e Restrições

      Tabela    Coluna Tipo/Tamanho           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGCONEXAO   USUARIO VARCHAR2(80)             Usuário Conectado            OPERACIONAL                        —
PCLOGCONEXAO   MAQUINA VARCHAR2(80) Máquina que foi feita o login            OPERACIONAL                        —
PCLOGCONEXAO DTCONEXAO         DATE               Data da Conexão            OPERACIONAL                        —
PCLOGCONEXAO  PROGRAMA VARCHAR2(80)               Rotina Acessada            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*