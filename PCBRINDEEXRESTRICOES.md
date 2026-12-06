# 📊 Tabela: PCBRINDEEXRESTRICOES

### Estrutura de Colunas e Restrições

              Tabela     Coluna Tipo/Tamanho                                                                                                                                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBRINDEEXRESTRICOES    CODBREX  NUMBER(6,0)                                                                                                                                            Código da campanha.            OPERACIONAL                        —
PCBRINDEEXRESTRICOES  VALIDACAO  VARCHAR2(2)                                                                                                 Tipo de validação para a restrição, "P"roibido ou "E"xclusivo.            OPERACIONAL                        —
PCBRINDEEXRESTRICOES       TIPO  VARCHAR2(2) Tipo do objeto a ser validado para a restrição, "R"egião, "P"raça, Redes de Clientes "RC", "C"lientes, Cliente Principal "CP", "CL"asse de Venda dos clientes.            OPERACIONAL                        —
PCBRINDEEXRESTRICOES     CODIGO  NUMBER(6,0)                                                                                                              Código do objeto a ser validado, quando numérico.            OPERACIONAL                        —
PCBRINDEEXRESTRICOES    CODIGOA  VARCHAR2(6)                                                                                                          Código do objeto a ser validado, quando Alfanumérico.            OPERACIONAL                        —
PCBRINDEEXRESTRICOES GRUPOREGRA  NUMBER(6,0)                                                                                                                                               Código da regra.            OPERACIONAL                        —
PCBRINDEEXRESTRICOES DTMXSALTER         DATE                                                                                                                                                            Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*