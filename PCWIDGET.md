# 📊 Tabela: PCWIDGET

### Estrutura de Colunas e Restrições

  Tabela      Coluna Tipo/Tamanho                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCWIDGET   ID_WIDGET       NUMBER                       Identificador único.    CHAVE PRIMÁRIA (PK)                        —
PCWIDGET        NOME VARCHAR2(45)                            Nome do widget.            OPERACIONAL                        —
PCWIDGET       MODEL         CLOB Parâmetros default ou salvos pelo usuário.            OPERACIONAL                        —
PCWIDGET CODE_ROTINA VARCHAR2(45)                Código da rotina vinculada.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*