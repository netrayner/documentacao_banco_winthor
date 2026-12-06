# 📊 Tabela: PCCONFIGFATURAMENTOGATILHO

### Estrutura de Colunas e Restrições

                    Tabela          Coluna Tipo/Tamanho                                                                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONFIGFATURAMENTOGATILHO      CODGATILHO  NUMBER(6,0)                                                                                 CHAVE PRIMARIA    CHAVE PRIMÁRIA (PK)                        —
PCCONFIGFATURAMENTOGATILHO            TIPO VARCHAR2(30)                                                                                TIPO DO GATILHO            OPERACIONAL                        —
PCCONFIGFATURAMENTOGATILHO         GATILHO VARCHAR2(20)                                                                               VALOR DO GATILHO            OPERACIONAL                        —
PCCONFIGFATURAMENTOGATILHO CODCONFIGURACAO  NUMBER(6,0) UTILZADA PARA ESPECIFICAR QUAL CONFIGURACAO DO FATURAMENTO AUTOMATICO ESTA ATRELADO AO GATILHO            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*