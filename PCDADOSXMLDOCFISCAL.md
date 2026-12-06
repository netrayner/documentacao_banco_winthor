# 📊 Tabela: PCDADOSXMLDOCFISCAL

### Estrutura de Colunas e Restrições

             Tabela     Coluna  Tipo/Tamanho                                                                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDADOSXMLDOCFISCAL   CHAVENFE  VARCHAR2(45)                                                       Chave de acesso da nota fiscal.            OPERACIONAL                        —
PCDADOSXMLDOCFISCAL     TAGXML VARCHAR2(200)                                                                Caminho da tag do xml.            OPERACIONAL                        —
PCDADOSXMLDOCFISCAL      VALOR VARCHAR2(800)                                                                  Valor da tag do xml.            OPERACIONAL                        —
PCDADOSXMLDOCFISCAL  ESTRUTURA VARCHAR2(200)                      Coluna de agrupamento por tag pai (emitente, destinatario, etc).            OPERACIONAL                        —
PCDADOSXMLDOCFISCAL CAMPOIDENT  VARCHAR2(40) Campo de identificação do conjunto agrupado (numero da nota, código do produto, etc).            OPERACIONAL                        —
PCDADOSXMLDOCFISCAL VALORIDENT VARCHAR2(200)                                                      Valor do campo de identificação.            OPERACIONAL                        —
PCDADOSXMLDOCFISCAL DTCADASTRO          DATE                                                                     Data de cadastro.            OPERACIONAL                        —
PCDADOSXMLDOCFISCAL     NUMSEQ  NUMBER(20,0)                                                         Sequência do produto na nota.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*