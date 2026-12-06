# 📊 Tabela: PCMANIFESTOELETRONICOCOMPPGTO

### Estrutura de Colunas e Restrições

                       Tabela              Coluna Tipo/Tamanho                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMANIFESTOELETRONICOCOMPPGTO           NUMEVENTO NUMBER(10,0)            Número sequencial do evento            OPERACIONAL                        —
PCMANIFESTOELETRONICOCOMPPGTO        TPCOMPONENTE  VARCHAR2(2)                     Tipo do Componente            OPERACIONAL                        —
PCMANIFESTOELETRONICOCOMPPGTO        VLCOMPONENTE NUMBER(13,2)                    Valor do Componente            OPERACIONAL                        —
PCMANIFESTOELETRONICOCOMPPGTO DESCRICAOCOMPONENTE VARCHAR2(60) Descrição do componente do tipo Outros            OPERACIONAL                        —
PCMANIFESTOELETRONICOCOMPPGTO          VLCONTRATO NUMBER(13,2)                Valor total do contrato            OPERACIONAL                        —
PCMANIFESTOELETRONICOCOMPPGTO              INDPAG  NUMBER(1,0)        Indicador da Forma de Pagamento            OPERACIONAL                        —
PCMANIFESTOELETRONICOCOMPPGTO          NUMSEQCOMP NUMBER(10,0)        Número sequencial do componente            OPERACIONAL                        —
PCMANIFESTOELETRONICOCOMPPGTO        NUMTRANSACAO NUMBER(10,0)                     Transação do MDF-e            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*