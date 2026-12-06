# 📊 Tabela: PCUSUARIOLICENCA

### Estrutura de Colunas e Restrições

          Tabela         Coluna  Tipo/Tamanho                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCUSUARIOLICENCA      USUARIOID  VARCHAR2(32)           Identificador do usuário            OPERACIONAL                        —
PCUSUARIOLICENCA      CODPERFIL   NUMBER(6,0)                   Código do Perfil            OPERACIONAL                        —
PCUSUARIOLICENCA  IDENTIFICADOR VARCHAR2(100) Identificador do device autorizado            OPERACIONAL                        —
PCUSUARIOLICENCA USUARIOWINTHOR   NUMBER(8,0)       Código do usuário no WinThor            OPERACIONAL                        —
PCUSUARIOLICENCA      USUARIOOS  VARCHAR2(60)          Usuário logado no windows            OPERACIONAL                        —
PCUSUARIOLICENCA        MAQUINA  VARCHAR2(60)       Dóminio e máquina do usuário            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*