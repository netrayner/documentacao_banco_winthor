# 📊 Tabela: PCEMAILUSUARIO

### Estrutura de Colunas e Restrições

        Tabela          Coluna  Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCEMAILUSUARIO  CODIGO_USUARIO  NUMBER(10,0)      CODIGO_USUARIO    CHAVE PRIMÁRIA (PK)                        —
PCEMAILUSUARIO   CODIGO_ROTINA  NUMBER(10,0)       CODIGO_ROTINA    CHAVE PRIMÁRIA (PK)                        —
PCEMAILUSUARIO            NOME  VARCHAR2(35)                NOME            OPERACIONAL                        —
PCEMAILUSUARIO           EMAIL VARCHAR2(256)               EMAIL            OPERACIONAL                        —
PCEMAILUSUARIO           SENHA  VARCHAR2(35)               SENHA            OPERACIONAL                        —
PCEMAILUSUARIO CODIGO_SERVIDOR  NUMBER(10,0)     CODIGO_SERVIDOR CHAVE ESTRANGEIRA (FK)       PCINFORMACAOSERVIDOR

---
*Documentação gerada automaticamente.*