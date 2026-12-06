# 📊 Tabela: PCINSTCARIDADE

### Estrutura de Colunas e Restrições

        Tabela           Coluna  Tipo/Tamanho                                                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINSTCARIDADE CODINSTDOACAOTEF   NUMBER(6,0)                        Código da Instituição para doação via troco TEF    CHAVE PRIMÁRIA (PK)                        —
PCINSTCARIDADE        CODFORNEC   NUMBER(6,0)                           Código do Fornecedor vinculado a Instituição            OPERACIONAL                        —
PCINSTCARIDADE         CODCONTA  NUMBER(10,0)                   Código da conta gerencial para lançamento de valores            OPERACIONAL                        —
PCINSTCARIDADE             NOME VARCHAR2(100)                                        Nome da Instituição para doação            OPERACIONAL                        —
PCINSTCARIDADE              CGC  VARCHAR2(18)                                Numero do CPF ou do CNPJ da Instituição            OPERACIONAL                        —
PCINSTCARIDADE           TIPOFJ   VARCHAR2(1)                                 Tipo da Instituição Física ou Jurídica            OPERACIONAL                        —
PCINSTCARIDADE            ENDER VARCHAR2(150)                                                Endereço da Instituição            OPERACIONAL                        —
PCINSTCARIDADE           BAIRRO VARCHAR2(100)                                                  Bairro da Instituição            OPERACIONAL                        —
PCINSTCARIDADE        CODCIDADE   NUMBER(6,0)            Código da Cidade da Instituição que contém o Código do IBGE            OPERACIONAL                        —
PCINSTCARIDADE               IE  VARCHAR2(15)                                      Inscrição Estadual da Instituição            OPERACIONAL                        —
PCINSTCARIDADE         TELEFONE  VARCHAR2(20)                           Numero do Telefone de Contato da Instituição            OPERACIONAL                        —
PCINSTCARIDADE      DEBITARTAXA   VARCHAR2(1) Se a taxa administrativa do cartão será descontada do valor doado. S/N            OPERACIONAL                        —
PCINSTCARIDADE            ATIVO   VARCHAR2(1)      Situação ativa do cadastro da Instituição, S = Ativo, N = Inativo            OPERACIONAL                        —
PCINSTCARIDADE       DTCADASTRO          DATE                                        Data do Cadastro da Instituição            OPERACIONAL                        —
PCINSTCARIDADE       DTULTALTER          DATE                    Data da ultima alteração do cadastro da Instituição            OPERACIONAL                        —
PCINSTCARIDADE  CODFUNCULTALTER   NUMBER(8,0)                                 Código do funcionário ultima alteração            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*