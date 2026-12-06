# 📊 Tabela: PCAGENDAREPOSICAO

### Estrutura de Colunas e Restrições

           Tabela     Coluna Tipo/Tamanho                                                                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAGENDAREPOSICAO      CODCD  VARCHAR2(2)                                                                  Filial de Origem (CD)            OPERACIONAL                        —
PCAGENDAREPOSICAO    CODLOJA  VARCHAR2(2)                                                               Filial de Destino (Loja)            OPERACIONAL                        —
PCAGENDAREPOSICAO TIPOEVENTO  VARCHAR2(2)               Tipo de Evento - [1-Sub-Categoria; 2-Categoria; 3-Seção; 4-Departamento]            OPERACIONAL                        —
PCAGENDAREPOSICAO  CODEVENTO  VARCHAR2(6)                           Código do Evento que dependerá o Tipo de Evento selecionado.            OPERACIONAL                        —
PCAGENDAREPOSICAO    SEGUNDA  VARCHAR2(1) Informa se haverá reposicao de produto na segunda-feira. (S)im - (N)ao - Default = Não            OPERACIONAL                        —
PCAGENDAREPOSICAO      TERCA  VARCHAR2(1)   Informa se haverá reposicao de produto na terça-feira. (S)im - (N)ao - Default = Não            OPERACIONAL                        —
PCAGENDAREPOSICAO     QUARTA  VARCHAR2(1)  Informa se haverá reposicao de produto na quarta-feira. (S)im - (N)ao - Default = Não            OPERACIONAL                        —
PCAGENDAREPOSICAO     QUINTA  VARCHAR2(1)  Informa se haverá reposicao de produto na quinta-feira. (S)im - (N)ao - Default = Não            OPERACIONAL                        —
PCAGENDAREPOSICAO      SEXTA  VARCHAR2(1)   Informa se haverá reposicao de produto na sexta-feira. (S)im - (N)ao - Default = Não            OPERACIONAL                        —
PCAGENDAREPOSICAO     SABADO  VARCHAR2(1)        Informa se haverá reposicao de produto no sábado. (S)im - (N)ao - Default = Não            OPERACIONAL                        —
PCAGENDAREPOSICAO    DOMINGO  VARCHAR2(1)       Informa se haverá reposicao de produto no domingo. (S)im - (N)ao - Default = Não            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*