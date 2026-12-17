# 📊 Tabela: PCDESCONTOLOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODDESCONTO | NUMBER(8,0) | Chave Primária. | CHAVE PRIMÁRIA (PK) | — |
| CODCLI | NUMBER(6,0) | Código do Cliente. | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | Código do Departamento. | OPERACIONAL | — |
| CODSEC | NUMBER(6,0) | Código da Seção. | OPERACIONAL | — |
| CODCATEGORIA | NUMBER(6,0) | Código da Categoria. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do Produto. | OPERACIONAL | — |
| PERCDESC | NUMBER(10,4) | Percentual de Desconto. | OPERACIONAL | — |
| DTINICIO | DATE | Data Inicio. | OPERACIONAL | — |
| DTFIM | DATE | Data Fim. | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Código do Usuário. | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Código do Plano de Pagamento. | OPERACIONAL | — |
| BASECREDDEBRCA | VARCHAR2(1) | Crédito RCA. | OPERACIONAL | — |
| UTILIZADESCREDE | VARCHAR2(1) | Utiliza Desconto Rede. | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do Fornecedor. | OPERACIONAL | — |
| CODSUPERVISOR | NUMBER(4,0) | Código do Supervisor. | OPERACIONAL | — |
| TIPOVENDA | VARCHAR2(2) | Tipo de Venda. | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Código da Região. | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Código do Func. que realizou o lançamento. | OPERACIONAL | — |
| DATALANC | DATE | Data do Lançamento. | OPERACIONAL | — |
| UF | VARCHAR2(2) | Unidade da Federação. | OPERACIONAL | — |
| CODATIV | NUMBER(6,0) | Ramo de Atividade. | OPERACIONAL | — |
| ORIGEMPED | VARCHAR2(1) | Origem do Pedido. | OPERACIONAL | — |
| CODPRACA | NUMBER(4,0) | Código da Praça. | OPERACIONAL | — |
| CODPRODPRINC | NUMBER(6,0) | Código do Produto Principal. | OPERACIONAL | — |
| NUMORCA | NUMBER(10,0) | Número do Orçamento. | OPERACIONAL | — |
| TIPOCLIMED | VARCHAR2(2) | Tipo Cliente. | OPERACIONAL | — |
| PERCDESCFORNEC | NUMBER(10,4) | Percentual de Desconto Fornecedor. | OPERACIONAL | — |
| CLASSEVENDA | VARCHAR2(1) | Classe de Venda do Cliente. | OPERACIONAL | — |
| APLICADESCONTO | VARCHAR2(1) | Aplica Desconto Automático. | OPERACIONAL | — |
| TIPOCARGA | VARCHAR2(1) | Tipo de Entrega. | OPERACIONAL | — |
| CREDITASOBREPOLITICA | VARCHAR2(1) | Credita RCA na venda com preço maior que política de desconto. | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Tipo de Desconto. | OPERACIONAL | — |
| PERCDESCFIN | NUMBER(10,4) | Percentual de Desconto Financeiro. | OPERACIONAL | — |
| PERDESCFORNEC | NUMBER(10,4) | Percentual de Desconto do Fornecedor. | OPERACIONAL | — |
| ALTERAPTABELA | VARCHAR2(1) | Alterar Preço de Tabela. | OPERACIONAL | — |
| TIPOAPLICDESCONTOCB | VARCHAR2(1) | Tipo de Aplicação do Desconto. | OPERACIONAL | — |
| CODPRODCB | NUMBER(6,0) | Código do Produto que é item da Cesta. | OPERACIONAL | — |
| PERCCCOMPROFISSIONALMINIMO | NUMBER(8,4) | Valor mínimo do percentual de comissão de profissional permitido para orçamento. | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data Fim. | OPERACIONAL | — |
| CODFUNCEXCLUSAO | NUMBER(8,0) | Usuário Exclusão. | OPERACIONAL | — |
| DATAULTALTER | DATE | Indica a data da última alteração. | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Indica o código do funcionario da última alteração. | OPERACIONAL | — |
| AREAATUACAO | VARCHAR2(1) | Indica a área de atuação do RCA. | OPERACIONAL | — |
| QTDEMAXIMAPOLITICA | NUMBER(10,4) | Indica a quantidade máxima da política.\|Campo do tipo numérico, de tamanho 10, com 4 casas decimais. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial.\|Campo do tipo caracter, de tamanho 2. | OPERACIONAL | — |
| QTDEMAXIMAPEDIDO | NUMBER(10,4) | Indica a quantidade máxima do pedido.\|Campo do tipo numérico, de tamanho 10, com 4 casas decimais. | OPERACIONAL | — |
| CODGRUPO | NUMBER(10,0) | Indica o código do grupo de desconto. | OPERACIONAL | — |
| APENASPLPAGMAX | VARCHAR2(1) | Utilizr plano de pagamento máximo na venda. | OPERACIONAL | — |
| PERCOMMINT | NUMBER(10,4) | % Comissao vendedor interno. | OPERACIONAL | — |
| PERCOMREP | NUMBER(10,4) | % Comissao representante. | OPERACIONAL | — |
| PERCOMEXT | NUMBER(10,4) | % Comissao vendedor externo. | OPERACIONAL | — |
| APLICADESCSIMPLESNACIONAL | VARCHAR2(1) | Aplica Desconto simples nacional. | OPERACIONAL | — |
| CODMARCA | NUMBER(8,0) | Código da marca | OPERACIONAL | — |
| CODREDE | NUMBER(4,0) | Código da rede de Clientes | OPERACIONAL | — |
| CONSIDERACALCGIROMEDIC | VARCHAR2(1) | Considera no Cálculo do Giro (Medicamentos) | OPERACIONAL | — |
| CODIDENTIFICADOR | NUMBER(10,0) | Código identificador de politicas | OPERACIONAL | — |
| PRECOFIXO | NUMBER(10,4) | PREÇO DESCONTO | OPERACIONAL | — |
| CODCLICONV | NUMBER(8,0) | CÓDIGO DO CLIENTE CONVENIADO | OPERACIONAL | — |
| QTDEMINDESCONTO | NUMBER(8,0) | QUANTIDADE MINÍMA PARA SER CONCEDIDO O DESCONTO | OPERACIONAL | — |
| SUBCATEGORIA | NUMBER(8,0) | SUBCATEGORIA DO PRODUTO | OPERACIONAL | — |
| FISCALCAIXA | VARCHAR2(1) | SE O DESCONTO É SOMENTE PARA O FISCAL DE CAIXA | OPERACIONAL | — |
| CODGRUPOREST | NUMBER(6,0) | Código do grupo de restrição | OPERACIONAL | — |
| TIPOGRUPOREST | VARCHAR2(2) | Tipo do grupo de restrição | OPERACIONAL | — |
| PERCDESCMAX | NUMBER(10,4) | Percentual máximo de desconto no preço à vista | OPERACIONAL | — |
| QTINI | NUMBER(10,4) | Quantidade inicial para desconto | OPERACIONAL | — |
| QTFIM | NUMBER(10,4) | Quantidade final para desconto | OPERACIONAL | — |
| VLRMINIMO | NUMBER(18,6) | Valor mínimo para desconto | OPERACIONAL | — |
| VLRMAXIMO | NUMBER(18,6) | Valor máximo para desconto | OPERACIONAL | — |
| TIPODESCONTO | VARCHAR2(1) | Tipo desconto | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Sem descrição | OPERACIONAL | — |
| CLASSEPROD | VARCHAR2(1) | Classe de Produto | OPERACIONAL | — |
| QTDAPLICACOESDESC | NUMBER(10,4) | Log da Quandidade maxima de itens que podem ser vendidos para esse politica de desconto | OPERACIONAL | — |
| QTMINESTPARADESC | NUMBER(10,4) | Log da Quantidade mínima de estoque para conceder desconto | OPERACIONAL | — |
| CODDESCONTOID | NUMBER(16,0) | Código de identificação que vincula todas as politicas de descontos criadas a partir da mesma inclusão. | OPERACIONAL | — |
| PERCFORNEC | NUMBER(10,4) | Percentual custeado pelo fornecedor | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(100) | Indica a descrição da metodologia da campanha de desconto | OPERACIONAL | — |
| NUMVERBA | NUMBER(8,0) | Nr. da verba atribuída a campanha. | OPERACIONAL | — |
| PERCCUSTFORNEC | NUMBER(12,4) | Percentual custeado pelo fornecedor. | OPERACIONAL | — |
| TIPOENTREGA | VARCHAR2(2) | Tipo de Entrega | OPERACIONAL | — |
| COMISSAOPRIORITARIA | VARCHAR2(1) | Considera o percentual de desconto encontrado após aplicada a política de desconto na validação da Comissão, para que a comissão da Política seja acatada. | OPERACIONAL | — |
| CODDESCRICAO | NUMBER(6,0) | Código da descrição PCDESCRDESCONTO | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(100) | Observações da movimentação (exclusão) da política de desconto para o log. | OPERACIONAL | — |
| CODPROMOCAOMED | NUMBER(9,0) | Código da Promoção | OPERACIONAL | — |
| CODLINHAPROD | NUMBER(6,0) | Código da Linha do Produto | OPERACIONAL | — |
| TIPOPOLITICAPROMOCAOMED | VARCHAR2(1) | Tipo Política | OPERACIONAL | — |
| INICIOINTERVALOPROMOCAOMED | NUMBER(10,4) | Início Intervalo da Promoção | OPERACIONAL | — |
| FIMINTERVALOPROMOCAOMED | NUMBER(10,4) | Fim do Intervalo da Promoção | OPERACIONAL | — |
| PRECOFIXOPROMOCAOMED | NUMBER(18,6) | Preço Fixo | OPERACIONAL | — |
| PARTICIPACOMISSGARANTIDA | VARCHAR2(1) | Participa Comissão Garantida | OPERACIONAL | — |
| PERCDESCBASERCA | NUMBER(10,4) | Percentual de Desconto Base RCA | OPERACIONAL | — |
| PERCBONIFICMERC | NUMBER(10,4) | Percentual Bonificação | OPERACIONAL | — |
| PERCMARKUPMED | NUMBER(10,4) | Percentual Marckup | OPERACIONAL | — |
| VALORCOTAMED | NUMBER(18,2) | Valor Cota | OPERACIONAL | — |
| CODIGOINTEGRACAOWMS | VARCHAR2(20) | Código Integração WMS | OPERACIONAL | — |
| VLDESCCMVPROMOCAOMED | NUMBER(18,6) | Valor Desconto CMV Promoção | OPERACIONAL | — |
| IGNORARMARGEMMINIMAPLANOPGTO | VARCHAR2(1) | Ignorar margem mínima do plano de pagamento | OPERACIONAL | — |
| CODFILTROAVANCADO | NUMBER(10,0) | Código do Filtro Avançado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
