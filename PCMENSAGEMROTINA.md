# 📊 Tabela: PCMENSAGEMROTINA

### Estrutura de Colunas e Restrições

          Tabela            Coluna   Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMENSAGEMROTINA            CODIGO    NUMBER(6,0)    Indica o código mensagem.    CHAVE PRIMÁRIA (PK)                        —
PCMENSAGEMROTINA            TITULO   VARCHAR2(60)    Indica o titulo mensagem.            OPERACIONAL                        —
PCMENSAGEMROTINA    DESCRICAOCURTA  VARCHAR2(100) Indica a descrição mensagem.            OPERACIONAL                        —
PCMENSAGEMROTINA DESCRICAOCOMPLETA  VARCHAR2(200)  Indica o conteúdo mensagem.            OPERACIONAL                        —
PCMENSAGEMROTINA         CODROTINA    NUMBER(6,0)      Indica o código rotina.    CHAVE PRIMÁRIA (PK)                        —
PCMENSAGEMROTINA       ORIENTACOES VARCHAR2(4000)                          Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*