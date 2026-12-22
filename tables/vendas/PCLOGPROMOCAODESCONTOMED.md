# 📊 Tabela: PCLOGPROMOCAODESCONTOMED

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODDESCONTO | NUMBER(8,0) | Código do desconto | CHAVE PRIMÁRIA (PK) | — |
| CODCLI | NUMBER(9,0) | Código do Cliente | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | Código do Departamento | OPERACIONAL | — |
| CODSEC | NUMBER(6,0) | Código da Seção | OPERACIONAL | — |
| CODCATEGORIA | NUMBER(6,0) | Código da Categoria | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do Produto | OPERACIONAL | — |
| PERCDESC | NUMBER(10,4) | Percentual de Desconto | OPERACIONAL | — |
| DTINICIO | DATE | Data Inicio | CHAVE PRIMÁRIA (PK) | — |
| DTFIM | DATE | Data Final | CHAVE PRIMÁRIA (PK) | — |
| CODUSUR | NUMBER(4,0) | Código do RCA | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Código do Plano de Pagamento | OPERACIONAL | — |
| BASECREDDEBRCA | VARCHAR2(1) | Usa Déb/Créd RCA | OPERACIONAL | — |
| UTILIZADESCREDE | VARCHAR2(1) | Utiliza Desconto Rede | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do Fornecedor | OPERACIONAL | — |
| CODSUPERVISOR | NUMBER(4,0) | Código do Supervisor | OPERACIONAL | — |
| TIPOVENDA | VARCHAR2(2) | Tipo Venda | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Número da Região | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Código Funcionário Lançamento | OPERACIONAL | — |
| DATALANC | DATE | Data do Lançamento | OPERACIONAL | — |
| UF | VARCHAR2(2) | UF do Cliente | OPERACIONAL | — |
| CODATIV | NUMBER(6,0) | Código do Ramo de Atividade | OPERACIONAL | — |
| ORIGEMPED | VARCHAR2(1) | Origem do Pedido | OPERACIONAL | — |
| CODPRACA | NUMBER(4,0) | Código da Praça | OPERACIONAL | — |
| CODPRODPRINC | NUMBER(6,0) | Código do Produto Principal | OPERACIONAL | — |
| NUMORCA | NUMBER(10,0) | Número do Orçamento | OPERACIONAL | — |
| TIPOCLIMED | VARCHAR2(2) | Tipo Cliente Medicamentos | OPERACIONAL | — |
| PERCDESCFORNEC | NUMBER(10,4) | Percentual de Desconto do Fornecedor | OPERACIONAL | — |
| CLASSEVENDA | VARCHAR2(1) | Classe Venda | OPERACIONAL | — |
| APLICADESCONTO | VARCHAR2(1) | Aplica Desconto automaticamente | OPERACIONAL | — |
| TIPOCARGA | VARCHAR2(1) | Tipo Carga | OPERACIONAL | — |
| CREDITASOBREPOLITICA | VARCHAR2(1) | Credita c/c RCA | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Tipo do desconto | OPERACIONAL | — |
| PERCDESCFIN | NUMBER(10,4) | Percentual de Desconto Financeiro | OPERACIONAL | — |
| PERDESCFORNEC | NUMBER(10,4) | Perc Desc Fornecedor | OPERACIONAL | — |
| ALTERAPTABELA | VARCHAR2(1) | Alterar P Tabela | OPERACIONAL | — |
| TIPOAPLICDESCONTOCB | VARCHAR2(1) | Tipo Aplicação Desconto CB | OPERACIONAL | — |
| CODPRODCB | NUMBER(6,0) | Código Produto CB | OPERACIONAL | — |
| PERCCCOMPROFISSIONALMINIMO | NUMBER(8,4) | Percentual Comissão Profissional | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data da Exclusão | CHAVE PRIMÁRIA (PK) | — |
| CODFUNCEXCLUSAO | NUMBER(8,0) | Código Funcionário da Exclusão | OPERACIONAL | — |
| DATAULTALTER | DATE | Data última alteração | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Código funcionário alteração | OPERACIONAL | — |
| AREAATUACAO | VARCHAR2(1) | Área atuação | OPERACIONAL | — |
| QTDEMAXIMAPOLITICA | NUMBER(10,4) | Qtde Máxima Política | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| QTDEMAXIMAPEDIDO | NUMBER(10,4) | Qtde máxima pedido | OPERACIONAL | — |
| CODGRUPO | NUMBER(10,0) | Código do grupo | OPERACIONAL | — |
| APENASPLPAGMAX | VARCHAR2(1) | Apenas plano pagamento máximo | OPERACIONAL | — |
| PERCOMMINT | NUMBER(10,4) | Percentual de comissão vendedor interno | OPERACIONAL | — |
| PERCOMREP | NUMBER(10,4) | Percentual de comissão do rca | OPERACIONAL | — |
| PERCOMEXT | NUMBER(10,4) | Percentual de comissão do vendedor externo | OPERACIONAL | — |
| APLICADESCSIMPLESNACIONAL | VARCHAR2(1) | Aplica desconto simples nacional | OPERACIONAL | — |
| CODMARCA | NUMBER(8,0) | Código da Marca | OPERACIONAL | — |
| CODREDE | NUMBER(4,0) | Código da Rede | OPERACIONAL | — |
| CONSIDERACALCGIROMEDIC | VARCHAR2(1) | Considera no cálculo do giro do medicamento | OPERACIONAL | — |
| CODIDENTIFICADOR | NUMBER(10,0) | Código identificador | OPERACIONAL | — |
| PRECOFIXO | NUMBER(10,4) | Preço Fixo | OPERACIONAL | — |
| CODCLICONV | NUMBER(8,0) | Código Cliente CONV | OPERACIONAL | — |
| QTDEMINDESCONTO | NUMBER(8,0) | Qtde mínima desconto | OPERACIONAL | — |
| SUBCATEGORIA | NUMBER(8,0) | Código da subcategoria | OPERACIONAL | — |
| FISCALCAIXA | VARCHAR2(1) | Fiscal Caixa | OPERACIONAL | — |
| CODGRUPOREST | NUMBER(6,0) | Código do grupo de restrição | OPERACIONAL | — |
| TIPOGRUPOREST | VARCHAR2(2) | Tipo grupo restrição | OPERACIONAL | — |
| PERCDESCMAX | NUMBER(10,4) | Percentual de desconto máxim | OPERACIONAL | — |
| QTINI | NUMBER(10,4) | Quantidade mínima | OPERACIONAL | — |
| QTFIM | NUMBER(10,4) | Quantidade final | OPERACIONAL | — |
| VLRMINIMO | NUMBER(18,6) | Valor Mínimo | OPERACIONAL | — |
| VLRMAXIMO | NUMBER(18,6) | Valor máximo | OPERACIONAL | — |
| TIPODESCONTO | VARCHAR2(1) | Tipo Desconto | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Código EAN | OPERACIONAL | — |
| CLASSEPROD | VARCHAR2(1) | Classe Produto | OPERACIONAL | — |
| QTDAPLICACOESDESC | NUMBER(10,4) | Qtde aplicações desconto | OPERACIONAL | — |
| QTMINESTPARADESC | NUMBER(10,4) | Qt minima para desc | OPERACIONAL | — |
| CODDESCONTOID | NUMBER(16,0) | Código desconto ID | OPERACIONAL | — |
| CODPROMOCAOMED | NUMBER(9,0) | Código da Promoção de Medicamentos | OPERACIONAL | — |
| CODLINHAPROD | NUMBER(6,0) | Código da Linha de Produto | OPERACIONAL | — |
| TIPOPOLITICAPROMOCAOMED | VARCHAR2(1) | Tipo de política da promoção | OPERACIONAL | — |
| INICIOINTERVALOPROMOCAOMED | NUMBER(10,4) | Inicio intervalo promoção MED | OPERACIONAL | — |
| FIMINTERVALOPROMOCAOMED | NUMBER(10,4) | Fim intervalo promoção medicamentos | OPERACIONAL | — |
| PARTICIPACOMISSGARANTIDA | VARCHAR2(1) | Participa da comissão garantida | OPERACIONAL | — |
| PERCDESCBASERCA | NUMBER(10,4) | Percentual desconto sobre pbaserca | OPERACIONAL | — |
| PERCBONIFICMERC | NUMBER(10,4) | Percentual de bonificação de mercadoria | OPERACIONAL | — |
| PERCMARKUPMED | NUMBER(10,4) | Percentual de markup de medicamentos | OPERACIONAL | — |
| PERCFORNEC | NUMBER(10,4) | Percentual Fornecedor | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(100) | Descrição da politica | OPERACIONAL | — |
| NUMVERBA | NUMBER(8,0) | Número da verba | OPERACIONAL | — |
| PERCCUSTFORNEC | NUMBER(12,4) | Percentual rebaixa custo fornecedor | OPERACIONAL | — |
| TIPOENTREGA | VARCHAR2(2) | Tipo Entrega | OPERACIONAL | — |
| VLDESCCMVPROMOCAOMED | NUMBER(18,6) | Valor desconto rebaixa CMV medicamento | OPERACIONAL | — |
| CODIGOINTEGRACAOWMS | VARCHAR2(20) | Código Integração WMS | OPERACIONAL | — |
| VALORCOTAMED | NUMBER(18,6) | Valor da Cota Medicamento | OPERACIONAL | — |
| PRECOFIXOPROMOCAOMED | NUMBER(18,6) | Preço Fixo da Promoção | OPERACIONAL | — |
| REGRAALTERARDESCONTO | VARCHAR2(1) | Regra de Alteração do Desconto/Preço | OPERACIONAL | — |
| QTCOMBOMED | NUMBER(10,4) | Quantidade no combo para promoções Kit Variável | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
