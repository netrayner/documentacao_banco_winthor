# 📊 Tabela: PCVERSAOOBJBD

### Estrutura de Colunas e Restrições

       Tabela               Coluna   Tipo/Tamanho                                                                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCVERSAOOBJBD           NOMEOBJETO   VARCHAR2(50)                                                               Nome do objeto no banco de dados.    CHAVE PRIMÁRIA (PK)                        —
PCVERSAOOBJBD             VERSAOPC   NUMBER(10,0)                                               Versão da rotina de atualização de objetos atual.            OPERACIONAL                        —
PCVERSAOOBJBD        VERSAOCLIENTE   NUMBER(10,0)                                          Versão da rotina de atualização de objetos no cliente.            OPERACIONAL                        —
PCVERSAOOBJBD           VALIDAROBJ    VARCHAR2(1)                                              Validar versionamento de objeto do banco de dados.            OPERACIONAL                        —
PCVERSAOOBJBD            MSGALERTA VARCHAR2(2000)                                Mensagem de alerta para atualização do objeto no banco de dados.            OPERACIONAL                        —
PCVERSAOOBJBD      DTATUALIZACAOPC           DATE                                                 Data da atualização do registro feito pela 560.            OPERACIONAL                        —
PCVERSAOOBJBD DTATUALIZACAOCLIENTE           DATE Data da atualização do registro feito pelas rotinas de atualização de objeto no banco de dados.            OPERACIONAL                        —
PCVERSAOOBJBD VALIDACAOOBRIGATORIA    VARCHAR2(1)              Define se a validação de versionamento de objetos do banco de dados é obrigatoria.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*