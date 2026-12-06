# 📊 Tabela: PCBOXWMS

### Estrutura de Colunas e Restrições

  Tabela            Coluna  Tipo/Tamanho                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBOXWMS            CODBOX   NUMBER(4,0)                           Codigo do Box    CHAVE PRIMÁRIA (PK)                        —
PCBOXWMS         DESCRICAO VARCHAR2(100)                       Descricao do Box.            OPERACIONAL                        —
PCBOXWMS       CODENDERECO   NUMBER(8,0)                      Endereco de Stage.            OPERACIONAL                        —
PCBOXWMS         CODFILIAL   VARCHAR2(2) Codigo de filtro para filial disitintas            OPERACIONAL                        —
PCBOXWMS DIGITOVERIFICADOR   NUMBER(9,0)               Dígito verificador do box            OPERACIONAL                        —
PCBOXWMS        CODESTEIRA   NUMBER(6,0)         Código da esteira dentro do Box            OPERACIONAL                        —
PCBOXWMS          QTPALETE   NUMBER(6,0)                   Quantidade de paletes            OPERACIONAL                        —
PCBOXWMS              PESO  NUMBER(12,6)                      CAPACIDADE EM PESO            OPERACIONAL                        —
PCBOXWMS            VOLUME  NUMBER(12,6)                     CAPACIADE EM VOLUME            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*