# 📊 Tabela: PCINT_PEDIDO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGOINTERNO | VARCHAR2(20) | Número da Nota Fiscal | OPERACIONAL | — |
| NUMPEDIDO | VARCHAR2(20) | Número do Pedido | OPERACIONAL | — |
| CNPJ_DEPOSITANTE | VARCHAR2(20) | CNPJ Depositante | OPERACIONAL | — |
| CNPJ_EMITENTE | VARCHAR2(20) | Saída=CNPJ Depositante / Entrada=CNPJ Fornecedor | OPERACIONAL | — |
| SEQUENCIA | VARCHAR2(20) | Série da Nota Fiscal | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Entrada = E / Saida = S | OPERACIONAL | — |
| DESCROPER | VARCHAR2(100) | Descrição da Operação | OPERACIONAL | — |
| CFOP | VARCHAR2(4) | CFOP | OPERACIONAL | — |
| DATA_EMISSAO | DATE | Data da Nota Fiscal | OPERACIONAL | — |
| PESSOA_DEST | VARCHAR2(1) | Destinatário - Física = F / Jurídica = J | OPERACIONAL | — |
| CODIGO_DEST | VARCHAR2(20) | Código do Destinatário | OPERACIONAL | — |
| NOME_DEST | VARCHAR2(60) | Destinatário - Razão Social | OPERACIONAL | — |
| FANTASIA_DEST | VARCHAR2(60) | Destinatário - Nome Fantaria | OPERACIONAL | — |
| CNPJ_DEST | VARCHAR2(20) | Destinatário - CNPJ Destinatario | OPERACIONAL | — |
| ENDERECO_DEST | VARCHAR2(80) | Destinatário - Endereço | OPERACIONAL | — |
| NUMEND_DEST | VARCHAR2(10) | Destinatário - Endereço Numero | OPERACIONAL | — |
| COMPLEMENTOEND_DEST | VARCHAR2(50) | Destinatário - Complemento | OPERACIONAL | — |
| BAIRRO_DEST | VARCHAR2(50) | Destinatário - Bairro | OPERACIONAL | — |
| CEP_DEST | VARCHAR2(8) | Destinatário - CEP | OPERACIONAL | — |
| CIDADE_DEST | VARCHAR2(40) | Destinatário - Cidade | OPERACIONAL | — |
| TELEFONE_DEST | VARCHAR2(20) | Destinatário - Telefone | OPERACIONAL | — |
| ESTADO_DEST | VARCHAR2(2) | Destinatário - Estado | OPERACIONAL | — |
| INSCRESTADUAL_DEST | VARCHAR2(20) | Destinatário - Inscrição Estadual | OPERACIONAL | — |
| INSCRMUNICIPAL_DEST | VARCHAR2(20) | Destinatário - Inscrição Municipal | OPERACIONAL | — |
| ENDERECO_ENTREGA | VARCHAR2(80) | Entrega - Endereço | OPERACIONAL | — |
| CIDADE_ENTREGA | VARCHAR2(40) | Entrega - Cidade | OPERACIONAL | — |
| BAIRRO_ENTREGA | VARCHAR2(50) | Entrega - Bairro | OPERACIONAL | — |
| ESTADO_ENTREGA | VARCHAR2(2) | Entrega - Estado | OPERACIONAL | — |
| CEP_ENTREGA | VARCHAR2(8) | Entrega - CEP | OPERACIONAL | — |
| CNPJ_ENTREGA | VARCHAR2(20) | Entrega - CNPJ | OPERACIONAL | — |
| INSCRESTADUAL_ENTREGA | VARCHAR2(20) | Entrega - Inscrição Estadual | OPERACIONAL | — |
| BASEICMS | NUMBER(12,0) | Base de Cálculo do ICMS | OPERACIONAL | — |
| VALORICMS | NUMBER(12,0) | Valor ICMS | OPERACIONAL | — |
| BASESUBSTITUICAO | NUMBER(12,0) | Base de Cálculo do ICMS Substituição | OPERACIONAL | — |
| VALORSUBSTITUICAO | NUMBER(12,0) | Valor do ICMS Substituição | OPERACIONAL | — |
| FRETE | NUMBER(12,0) | Valor do Frete | OPERACIONAL | — |
| SEGURO | NUMBER(12,0) | Valor do Seguro | OPERACIONAL | — |
| DESPESASACESSORIAS | NUMBER(12,0) | Outras Despesas Acessorias | OPERACIONAL | — |
| IPI | NUMBER(12,0) | Valor Total do IPI | OPERACIONAL | — |
| VLRPRODUTOS | NUMBER(12,0) | Valor Total dos Produtos | OPERACIONAL | — |
| VLRTOTAL | NUMBER(12,0) | Valor Total da Nota | OPERACIONAL | — |
| NOME_TRANSP | VARCHAR2(60) | Transportadora - Razão Social | OPERACIONAL | — |
| CNPJ_TRANSP | VARCHAR2(20) | Transportadora - CNPJ | OPERACIONAL | — |
| ENDERECO_TRANSP | VARCHAR2(80) | Transportadora - Endereço | OPERACIONAL | — |
| NUMEND_TRANSP | VARCHAR2(10) | Transportadora - Endereço Número | OPERACIONAL | — |
| BAIRRO_TRANSP | VARCHAR2(50) | Transportadora - Bairro | OPERACIONAL | — |
| CIDADE_TRANSP | VARCHAR2(40) | Transportadora - Cidade | OPERACIONAL | — |
| ESTADO_TRANSP | VARCHAR2(2) | Transportadora - Estado | OPERACIONAL | — |
| CEP_TRANSP | VARCHAR2(8) | Transportadora - CEP | OPERACIONAL | — |
| INSCRESTADUAL_TRANSP | VARCHAR2(20) | Transportadora - Inscrição Estadual | OPERACIONAL | — |
| CIFFOB | VARCHAR2(1) | Transporte - Frete = 1-Emitente / 2-Destinatário | OPERACIONAL | — |
| VEICULO | VARCHAR2(20) | Transporte - Placa do Veículo | OPERACIONAL | — |
| ESTADO_VEICULO | VARCHAR2(2) | Transporte - Estado | OPERACIONAL | — |
| QTDE | NUMBER(12,0) | Transporte - Quantidade | OPERACIONAL | — |
| ESPECIE | VARCHAR2(20) | Transporte - Espécie | OPERACIONAL | — |
| MARCA | VARCHAR2(20) | Transporte - Marca | OPERACIONAL | — |
| NUMERO | VARCHAR2(20) | Transporte - Número | OPERACIONAL | — |
| PESOLIQUIDO | NUMBER(12,0) | Transporte - Peso Líquido (gramas) | OPERACIONAL | — |
| PIS | NUMBER(12,0) | PIS | OPERACIONAL | — |
| COFINS | NUMBER(12,0) | Cofins | OPERACIONAL | — |
| CS | NUMBER(12,0) | Contribuição Social | OPERACIONAL | — |
| IR | NUMBER(12,0) | Imposto de Renda | OPERACIONAL | — |
| VALORISS | NUMBER(12,0) | Valor do ISS | OPERACIONAL | — |
| VALORSERVICOS | NUMBER(12,0) | Valor do Serviço | OPERACIONAL | — |
| IDMOVIMENTO | NUMBER(12,0) | Número da OR nas Entradas/ Saídas IDRomaneio | OPERACIONAL | — |
| IDNOTAFISCAL | NUMBER(12,0) | Identificado da Notafiscal - Corporativo | OPERACIONAL | — |
| GERAFINCEIRO | VARCHAR2(1) | Vai para o Acerto de Carga ou Não | OPERACIONAL | — |
| TIPODOCUMENTO | VARCHAR2(5) | Tipo do Documento Cobrança ¿ Dinheiro = D / Cheque = C / Boleto = B / X = Bonificação / Outros = T | OPERACIONAL | — |
| TIPOCARGA | VARCHAR2(10) | Tipo da Carga - Produtos Refrigerados, Secos, Especiais | OPERACIONAL | — |
| LIMITECORTE | NUMBER(12,0) | Valor Mínimo para cancelar o pedido. | OPERACIONAL | — |
| PAGINAGEOMAPA | NUMBER(12,0) | PAGINA GEO MAPA OU SETOR | OPERACIONAL | — |
| NUM_ITENS | NUMBER(12,0) | Sem descrição | OPERACIONAL | — |
| TIPONF | VARCHAR2(1) | Indica se o Registro é um Pedido (P) ou uma Nota Fiscal (N) | OPERACIONAL | — |
| ESTADO | VARCHAR2(1) | Indica o estado do Pedido/NotaFiscal (N) Bom, (D) Danificado, (T) Truncado ou Vencido. | OPERACIONAL | — |
| DATA_COLETA | DATE | Data prevista para retirada da transportadora. | OPERACIONAL | — |
| HORA_COLETA | VARCHAR2(8) | Hora prevista para retirada da transportadora. | OPERACIONAL | — |
| PESSOA_ENTREGA | VARCHAR2(1) | Entidade de Entrega - Física = F / Jurídica = J | OPERACIONAL | — |
| CODIGO_ENTREGA | VARCHAR2(20) | Entidade de Entrega - Código | OPERACIONAL | — |
| NOME_ENTREGA | VARCHAR2(60) | Entidade de Entrega - Razão Social | OPERACIONAL | — |
| FANTASIA_ENTREGA | VARCHAR2(60) | Entidade de Entrega - Nome Fantasia | OPERACIONAL | — |
| NUMEND_ENTREGA | VARCHAR2(10) | Entidade de Entrega - Endereço Numero | OPERACIONAL | — |
| COMPLEMENTOEND_ENTREGA | VARCHAR2(50) | Entidade de Entrega - Complemento | OPERACIONAL | — |
| NOMEREPRESENTANTE | VARCHAR2(60) | Nome do representante de vendas | OPERACIONAL | — |
| TELEFONE_REPRESENTANTE | VARCHAR2(20) | Telefone do representante de vendas | OPERACIONAL | — |
| CNPJ_UNIDADE | VARCHAR2(20) | CNPJ Da Unidade de Armazenagem | OPERACIONAL | — |
| FATURA | VARCHAR2(50) | Condições de Pgto | OPERACIONAL | — |
| DADOSADICIONAIS | VARCHAR2(200) | Dados adicionais | OPERACIONAL | — |
| ESTOQUEVERIFICADO | VARCHAR2(1) | Indica se a nota fiscal vai verificar estoque ou não | OPERACIONAL | — |
| CHAVEIDENTIFICACAOEXT | VARCHAR2(20) | Chave de identificação externa do documento | OPERACIONAL | — |
| CLASSIFICACAOCLIENTE | NUMBER(12,0) | Indica a classificação do Cliente para prioridade de liberação | OPERACIONAL | — |
| PRIORIDADE | VARCHAR2(1) | Indica a prioridade do valor do pedido. P, M, G | OPERACIONAL | — |
| PORCENTAGEMCXFECHADA | NUMBER(12,0) | Indica a porcentagem de caixa fechada para prioridade de liberação | OPERACIONAL | — |
| CHAVEACESSONFE | VARCHAR2(44) | Indica a chave de acesso da NFe. | OPERACIONAL | — |
| CNPJ_TRANSPREDESPACHO | VARCHAR2(20) | Transportadora Redespacho - CNPJ | OPERACIONAL | — |
| ENDERECO_CONSIG | VARCHAR2(80) | Consignatária - Endereço | OPERACIONAL | — |
| CIDADE_CONSIG | VARCHAR2(40) | Consignatária - Cidade | OPERACIONAL | — |
| BAIRRO_CONSIG | VARCHAR2(50) | Consignatária - Bairro | OPERACIONAL | — |
| ESTADO_CONSIG | VARCHAR2(2) | Consignatária - Estado | OPERACIONAL | — |
| CEP_CONSIG | VARCHAR2(8) | Consignatária - CEP | OPERACIONAL | — |
| CNPJ_CONSIG | VARCHAR2(20) | Consignatária - CNPJ | OPERACIONAL | — |
| INSCRESTADUAL_CONSIG | VARCHAR2(20) | Consignatária - Inscrição Estadual | OPERACIONAL | — |
| PESSOA_CONSIG | VARCHAR2(1) | Entidade Consignatária - Física = F / Jurídica = J | OPERACIONAL | — |
| CODIGO_CONSIG | VARCHAR2(20) | Entidade Consignatária - Código | OPERACIONAL | — |
| NOME_CONSIG | VARCHAR2(60) | Entidade Consignatária - Razão Social | OPERACIONAL | — |
| FANTASIA_CONSIG | VARCHAR2(60) | Entidade Consignatária - Nome Fantasia | OPERACIONAL | — |
| NUMEND_CONSIG | VARCHAR2(10) | Entidade Consignatária - Endereço Numero | OPERACIONAL | — |
| COMPLEMENTOEND_CONSIG | VARCHAR2(50) | Entidade Consignatária - Complemento | OPERACIONAL | — |
| STATUS | VARCHAR2(2) | Determina se o status da linha de registro, podendo o status definir se houve integração, se houve erro na tentativa de integração ou se está aguardando integração. | OPERACIONAL | — |
| CANCELAMENTO | VARCHAR2(1) | Determina se o pedido foi cancelado no WinThor | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(500) | Observação a ser gravada quando a integração resultar em erro. | OPERACIONAL | — |
| NUMERONOTAFISCAL | NUMBER(10,0) | Número da nota fiscal gerado no Winthor | OPERACIONAL | — |
| NUMCARREGAMENTO | NUMBER(10,0) | Número do carregamento gerado no WMS | OPERACIONAL | — |
| STATUSENTREGA | VARCHAR2(5) | Status da entrega do carregamento | OPERACIONAL | — |
| IDENTIFICADOR | VARCHAR2(60) | Identificador interno do registro | OPERACIONAL | — |
| RETORNARCARREGAMENTO | VARCHAR2(1) | Obriga ou não retornar o número do carregamento na volta do pedido | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
