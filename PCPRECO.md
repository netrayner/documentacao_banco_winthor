# 📊 Tabela: PCPRECO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| DATAALTER | DATE | Sem descrição | OPERACIONAL | — |
| CUSTOREAL | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PVENDAANT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PVENDA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| ROTINA | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| PERDESCMAXANT | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| PERDESCMAX | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| POFERTA | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| POFERTAANT | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| MATRICULA | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CUSTOFIN | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERDESCAUTORANT | NUMBER(6,3) | Sem descrição | OPERACIONAL | — |
| PERDESCAUTOR | NUMBER(6,3) | Sem descrição | OPERACIONAL | — |
| QTDESCAUTORANT | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| QTDESCAUTOR | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(16,0) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| OBS | VARCHAR2(80) | Motivo da Precificação abaixo da Margem Atual | OPERACIONAL | — |
| MARGEMIDEALANT | NUMBER(12,6) | Valor da Margem Ideal Anterior. | OPERACIONAL | — |
| MARGEMIDEALATUAL | NUMBER(12,6) | Valor da Margem Ideal Atual. | OPERACIONAL | — |
| QTMINATACANTERIOR | NUMBER(22,8) | Quantidade mínima de atacado anterior. | OPERACIONAL | — |
| PTABELA | NUMBER(18,6) | Simulação do preço futuro de venda/atual. | OPERACIONAL | — |
| PTABELAANT | NUMBER(18,6) | Simulação do preço futuro de venda/anterior. | OPERACIONAL | — |
| MARGEMIDEALATACANT | NUMBER(18,6) | Gravar margem Ideal Anterior. | OPERACIONAL | — |
| MARGEMIDEALATUALATAC | NUMBER(18,6) | Gravar margem Ideal. | OPERACIONAL | — |
| PVENDAATAC | NUMBER(12,3) | Indica o preço de venda por atacado. | OPERACIONAL | — |
| POFERTAATAC | NUMBER(12,2) | Indica o preço de oferta por atacado. | OPERACIONAL | — |
| POFERTAATACANT | NUMBER(12,2) | Indica o preço de oferta por atacado anterior. | OPERACIONAL | — |
| PVENDAATACANT | NUMBER(12,3) | Indica preço da venda por atacado anterior. | OPERACIONAL | — |
| DTOFERTAINI | DATE | Indica a data de oferta inicial. | OPERACIONAL | — |
| DTOFERTAFIM | DATE | Indica a data de oferta final. | OPERACIONAL | — |
| DTOFERTAATACINI | DATE | Indica a data de oferta atacado inicial. | OPERACIONAL | — |
| DTOFERTAATACFIM | DATE | Indica a data de oferta atacado final. | OPERACIONAL | — |
| QTMINATACATUAL | NUMBER(22,8) | Quantidade mínima de atacado atual. | OPERACIONAL | — |
| PERDESCMAXTABBALCAO | NUMBER(10,2) | % desconto futuro balcão | OPERACIONAL | — |
| PERDESCMAXTABBALCAOANT | NUMBER(10,2) | % desconto futuro balcão anterior | OPERACIONAL | — |
| MOTIVOOFERTA | VARCHAR2(60) | Motivo da oferta | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(40) | Programa responsavel pela alteração | OPERACIONAL | — |
| USUARIOREDE | VARCHAR2(40) | Grava usuário da rede | OPERACIONAL | — |
| MAQUINA | VARCHAR2(40) | Nome da máquina | OPERACIONAL | — |
| PVENDA1 | NUMBER(18,6) | Preço venda 1 | OPERACIONAL | — |
| PVENDA2 | NUMBER(18,6) | Preço venda 2 | OPERACIONAL | — |
| PVENDA3 | NUMBER(18,6) | Preço venda 3 | OPERACIONAL | — |
| PVENDA4 | NUMBER(18,6) | Preço venda 4 | OPERACIONAL | — |
| PVENDA5 | NUMBER(18,6) | Preço venda 5 | OPERACIONAL | — |
| PVENDA6 | NUMBER(18,6) | Preço venda 6 | OPERACIONAL | — |
| PVENDA7 | NUMBER(18,6) | Preço venda 7 | OPERACIONAL | — |
| PVENDA1ANT | NUMBER(18,6) | Preço venda anterior 1 | OPERACIONAL | — |
| PVENDA2ANT | NUMBER(18,6) | Preço venda anterior 2 | OPERACIONAL | — |
| PVENDA3ANT | NUMBER(18,6) | Preço venda anterior 3 | OPERACIONAL | — |
| PVENDA4ANT | NUMBER(18,6) | Preço venda anterior 4 | OPERACIONAL | — |
| PVENDA5ANT | NUMBER(18,6) | Preço venda anterior 5 | OPERACIONAL | — |
| PVENDA6ANT | NUMBER(18,6) | Preço venda anterior 6 | OPERACIONAL | — |
| PVENDA7ANT | NUMBER(18,6) | Preço venda anterior 7 | OPERACIONAL | — |
| PTABELA1ANT | NUMBER(18,6) | Preço tabela anterior 1 | OPERACIONAL | — |
| PTABELA2ANT | NUMBER(18,6) | Preço tabela anterior 2 | OPERACIONAL | — |
| PTABELA3ANT | NUMBER(18,6) | Preço tabela anterior 3 | OPERACIONAL | — |
| PTABELA4ANT | NUMBER(18,6) | Preço tabela anterior 4 | OPERACIONAL | — |
| PTABELA5ANT | NUMBER(18,6) | Preço tabela anterior 5 | OPERACIONAL | — |
| PTABELA6ANT | NUMBER(18,6) | Preço tabela anterior 6 | OPERACIONAL | — |
| PTABELA7ANT | NUMBER(18,6) | Preço tabela anterior 7 | OPERACIONAL | — |
| PTABELA1 | NUMBER(18,6) | Preço tabela 1 | OPERACIONAL | — |
| PTABELA2 | NUMBER(18,6) | Preço tabela 2 | OPERACIONAL | — |
| PTABELA3 | NUMBER(18,6) | Preço tabela 3 | OPERACIONAL | — |
| PTABELA4 | NUMBER(18,6) | Preço tabela 4 | OPERACIONAL | — |
| PTABELA5 | NUMBER(18,6) | Preço tabela 5 | OPERACIONAL | — |
| PTABELA6 | NUMBER(18,6) | Preço tabela 6 | OPERACIONAL | — |
| PTABELA7 | NUMBER(18,6) | Preço tabela 7 | OPERACIONAL | — |
| PERDESCMAXIDEAL | NUMBER(10,2) | % DESCONTO MAXIMO IDEAL VENDA | OPERACIONAL | — |
| PERDESCMAXIDEALANT | NUMBER(10,2) | % DESCONTO MAXIMO IDEAL VENDA ANTERIOR | OPERACIONAL | — |
| PERCCOMGARANTIDA | NUMBER(10,2) | % COMISSAO GARANTIDA | OPERACIONAL | — |
| PERCCOMGARANTIDAANT | NUMBER(10,2) | % COMISSAO GARANTIDA ANTERIOR | OPERACIONAL | — |
| PERDESCMAXAVISTA | NUMBER(10,2) | % DESCONTO MÁXIMO VENDA AVISTA | OPERACIONAL | — |
| PERDESCMAXAVISTAANT | NUMBER(10,2) | % DESCONTO MÁXIMO VENDA AVISTA ANTERIOR | OPERACIONAL | — |
| PERDESCMAXPOSSIVEL | NUMBER(10,2) | % DESCONTO MÁXIMO POSSÍVEL | OPERACIONAL | — |
| PERDESCMAXPOSSIVELANT | NUMBER(10,2) | % DESCONTO MÁXIMO POSSÍVEL ANTERIOR | OPERACIONAL | — |
| PTABELAATAC | NUMBER(18,6) | Preço futuro atacado | OPERACIONAL | — |
| PTABELAATACANT | NUMBER(18,6) | Preço futuro atacado anterior | OPERACIONAL | — |
| PVENDAWEB | NUMBER(18,6) | Preço venda web | OPERACIONAL | — |
| PVENDAWEBANT | NUMBER(18,6) | Preço venda web anterior | OPERACIONAL | — |
| PTABELAWEB | NUMBER(18,6) | Preço futuro web | OPERACIONAL | — |
| PTABELAWEBANT | NUMBER(18,6) | Preço futuro web anterior | OPERACIONAL | — |
| POFERTAWEB | NUMBER(18,6) | Preço oferta web | OPERACIONAL | — |
| POFERTAWEBANT | NUMBER(18,6) | Preço oferta web anterior | OPERACIONAL | — |
| DTOFERTAWEBINI | DATE | Data inicio oferta web | OPERACIONAL | — |
| DTOFERTAWEBFIM | DATE | Data fim oferta web | OPERACIONAL | — |
| PERDESCFOB | NUMBER(5,2) | Percentual de desconto do frete fob. | OPERACIONAL | — |
| PERDESCFOBANT | NUMBER(5,2) | Percentual de desconto do frete fob anterior. | OPERACIONAL | — |
| CUSTOPRECIFIC | NUMBER(18,6) | Custo utilizado na precificação. | OPERACIONAL | — |
| CUSTOPRECIFICTAB | NUMBER(18,6) | Custo utilizado na precificação tab. | OPERACIONAL | — |
| CUSTOPRECIFICANT | NUMBER(18,6) | Custo utilizado na precificação anterior. | OPERACIONAL | — |
| CUSTOPRECIFICTABANT | NUMBER(18,6) | Custo utilizado na precificação tab anterior. | OPERACIONAL | — |
| VLULTENTMES | NUMBER(18,6) | Média do valor da última entrada | OPERACIONAL | — |
| DTCANCEL | DATE | Data de exclusão da oferta | OPERACIONAL | — |
| CODOFERTA | NUMBER(5,0) | Número da oferta | OPERACIONAL | — |
| PRECOMINITABANT | NUMBER(18,6) | Preço mínimo de tabela anterior | OPERACIONAL | — |
| PRECOMINITABATUAL | NUMBER(18,6) | Preço mínimo de tabela atual | OPERACIONAL | — |
| JUSTIFICATIVAPRECO | VARCHAR2(50) | JUSTIFICATIVA DE ALTERACAO DE PRECO | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
