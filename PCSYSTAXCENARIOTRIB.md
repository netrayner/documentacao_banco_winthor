# 📊 Tabela: PCSYSTAXCENARIOTRIB

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID_CENARIO | VARCHAR2(7) | Id do cenário | CHAVE PRIMÁRIA (PK) | — |
| COD_PROD | NUMBER(7,0) | Código do produto | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(120) | Descrição do produto | OPERACIONAL | — |
| NCM | VARCHAR2(8) | Código do produto conforme a Nomenclatura Comum do Mercosul | OPERACIONAL | — |
| EX_TIPI | VARCHAR2(3) | Código do produto conforme a Nomenclatura Comum do Mercosul (Exceção) | OPERACIONAL | — |
| ORIGEM_PRODUTO | VARCHAR2(3) | Origem da Mercadoria ou Serviço | OPERACIONAL | — |
| CFOP | VARCHAR2(4) | Código CFOP (Código Fiscal de Operação e Prestação) | OPERACIONAL | — |
| CFOP_ENTRADA | VARCHAR2(4) | Código CFOP (Código Fiscal de Operação e Prestação) | OPERACIONAL | — |
| CEST | VARCHAR2(7) | Código Especificador da Substituição Tributária — Identifica mercadorias e bens passíveis de antecipação e de substituição tributária. | OPERACIONAL | — |
| ICMS_CST | VARCHAR2(3) | Código de Situação Tributária e Código de Situação da Operação — Simples Nacional — CSOSN. | OPERACIONAL | — |
| ICMS_BC_COMPOSICAO | VARCHAR2(3) | Código do indicador da fórmula para determinação da base de cálculo e valor do ICMS. | OPERACIONAL | — |
| ICMS_BC_COMPOSICAO_FCP | VARCHAR2(3) | Código do indicador da fórmula para determinação da base de cálculo e valor do FCP. | OPERACIONAL | — |
| ICMS_BC_COMPOSICAO_SN_ESPECIAL | VARCHAR2(3) | Código do indicador da fórmula para determinação da base de cálculo e valor do ICMS, caso o contribuinte não fosse enquadrado no Simples Nacional. | OPERACIONAL | — |
| ICMS_P_RED_BC | VARCHAR2(12) | Percentual de redução de base de cálculo. | OPERACIONAL | — |
| ICMS_PERCENTUAL_DIFERIMENTO | VARCHAR2(12) | Percentual do imposto diferido. | OPERACIONAL | — |
| ICMS_ALIQUOTA | VARCHAR2(12) | "Alíquota (em %). Se a operação for passível de Fundo de Combate a Pobreza, o percentual de alíquota virá acrescido do percentual relativo ao FCP. | OPERACIONAL | — |
| ICMS_ALIQUOTA_DESONERADA | VARCHAR2(12) | Alíquota (em %), incidente caso a operação fosse tributada. Deve ser utilizada para fins de cálculo do valor do ICMS desonerado (campo vICMSDeson da NF-e). | OPERACIONAL | — |
| ICMS_ALIQUOTA_CF | VARCHAR2(12) | Alíquota da mercadoria na venda para consumidor final, já incluído FCP (em %), quando houver. | OPERACIONAL | — |
| ICMS_ALIQUOTA_SN_ESPECIAL | VARCHAR2(12) | Alíquota que seria aplicável, caso o contribuinte não fosse enquadrado no Simples Nacional (em %). | OPERACIONAL | — |
| ICMS_FCP | VARCHAR2(12) | Percentual do ICMS relativo ao Fundo de Combate à Pobreza (FCP) embutido na alíquota (tag aliquota e aliquota_desonerada) correspondente ao fundo. | OPERACIONAL | — |
| ICMS_VALOR_PAUTA | VARCHAR2(18) | Valor da pauta. Valor utilizado para determinação do valor da base de cálculo do imposto. | OPERACIONAL | — |
| ICMS_UNIDADE_PAUTA | VARCHAR2(3) | Unidade de medida utilizada pela legislação para indicar um valor de pauta específico. | OPERACIONAL | — |
| ICMS_DIF_ALIQ_NAO_CONTRIB | VARCHAR2(12) | Percentual de diferencial de alíquotas. | OPERACIONAL | — |
| CREDITO_ICMS_PERCENTUAL_CREDIT | VARCHAR2(12) | Percentual de crédito a ser apropriado. | OPERACIONAL | — |
| ICMS_GENERICO | VARCHAR2(200) | Campo texto destinado ao retorno de uma ou mais informações de interesse do usuário para as quais não haja campo específico no leiaute. Vide Tabela "Campo genérico" | OPERACIONAL | — |
| ICMS_VIGENCIA_DE | VARCHAR2(20) | Data de início da vigência da tributação. | OPERACIONAL | — |
| ICMS_VIGENCIA_ATE | VARCHAR2(20) | Data de término da vigência da tributação. Quando estiver vazio indica que está vigente por tempo indeterminado. | OPERACIONAL | — |
| ICMS_DISPOSITIVO_LEGAL | VARCHAR2(200) | Norma legal que ampara a tributação indicada. | OPERACIONAL | — |
| ICMS_OBSERVACOES | VARCHAR2(200) | Indicação de um dispositivo legal que traz condições para a aplicação da tributação apresentada. | OPERACIONAL | — |
| ICMS_INF_ADICIONAIS | VARCHAR2(200) | Expressão obrigatória a constar no documento fiscal em decorrência do dispositivo legal da tributação apresentada. | OPERACIONAL | — |
| ICMS_ESTATISTICA | VARCHAR2(100) | Código indicador do campo que sofreu alteração em relação ao último retorno de tributação. É aceita lista de códigos, separados por pipe. | OPERACIONAL | — |
| ICMS_SEVERIDADE | VARCHAR2(1) | Este campo poderá ser utilizado para destacar alterações que provoquem maior impacto no resultado da tributação. O preenchimento indicará o nível de severidade, de menor (zero) até o maior (5). | OPERACIONAL | — |
| ICMS_ST_BC_COMPOSICAO | VARCHAR2(3) | Fórmula para determinação da base de cálculo do retido e valor do ICMS retido. | OPERACIONAL | — |
| ICMS_ST_BC_COMPOSICAO_FCP | VARCHAR2(3) | Código do indicador da fórmula para determinação da base de cálculo e valor do FCP. | OPERACIONAL | — |
| ICMS_ST_P_RED_BC_ST | VARCHAR2(12) | Percentual de redução de base de cálculo do imposto retido. | OPERACIONAL | — |
| ICMS_ST_ALIQUOTA_ST | VARCHAR2(12) | Alíquota (em %). Se a operação for passível de Fundo de Combate a Pobreza, o percentual de alíquota virá acrescido do percentual relativo ao FCP. | OPERACIONAL | — |
| ICMS_ST_FCP | VARCHAR2(12) | Percentual do ICMS relativo ao Fundo de Combate à Pobreza (FCP) embutido na alíquota (tag alíquota_st) correspondente ao fundo. | OPERACIONAL | — |
| ICMS_ST_CARGA_MEDIA | VARCHAR2(12) | Percentual utilizado para o cálculo (ST). Esse percentual é informado apenas nos casos de mercadoria destinada ao MT. | OPERACIONAL | — |
| ICMS_ST_MVA | VARCHAR2(12) | Percentual de Margem de Valor Agregado (original). Será utilizado no cálculo da substituição tributária quando os demais campos mva_ajustado, mva_lista_positiva_ajustado, mva_lista_negativa_ajustado, mva_lista_neutra_ajustado estiverem vazios. | OPERACIONAL | — |
| ICMSST_MVALISTAPOSITIVAAJUSTAD | VARCHAR2(12) | Percentual de Margem de Valor Agregado de produtos da lista positiva (ajustado). Somente para produtos farmacêuticos e medicamentos. | OPERACIONAL | — |
| ICMSST_MVALISTANEGATIVAAJUSTAD | VARCHAR2(12) | Percentual de Margem de Valor Agregado de produtos da lista negativa (ajustado). Somente para produtos farmacêuticos e medicamentos. | OPERACIONAL | — |
| ICMSST_MVALISTANEUTRAAJUSTADO | VARCHAR2(12) | Percentual de Margem de Valor Agregado de produtos da lista neutra (ajustado). Somente para produtos farmacêuticos e medicamentos. | OPERACIONAL | — |
| ICMS_ST_VALOR_PAUTA | VARCHAR2(18) | Valor da pauta (em R$). Utilizado para base de cálculo do imposto. | OPERACIONAL | — |
| ICMS_ST_UNIDADE_PAUTA | VARCHAR2(3) | Unidade de medida utilizada pela legislação para indicar um valor de pauta específico. | OPERACIONAL | — |
| ICMS_ST_GENERICO | VARCHAR2(200) | Campo texto destinado ao retorno de uma ou mais informações de interesse do usuário para as quais não haja campo específico no leiaute. Vide Tabela "Campo genérico" | OPERACIONAL | — |
| ICMS_ST_VIGENCIA_DE | VARCHAR2(20) | Data de início da vigência da tributação. | OPERACIONAL | — |
| ICMS_ST_VIGENCIA_ATE | VARCHAR2(20) | Data de término da vigência da tributação. Quando estiver vazio indica que está vigente por tempo indeterminado. | OPERACIONAL | — |
| ICMS_ST_DISPOSITIVO_LEGAL | VARCHAR2(200) | Norma legal que ampara a tributação indicada. | OPERACIONAL | — |
| ICMS_ST_OBSERVACOES | VARCHAR2(200) | Indicação de um dispositivo legal que traz condições para a aplicação da tributação apresentada. | OPERACIONAL | — |
| ICMS_ST_ESTATISTICA | VARCHAR2(100) | Código indicador do campo que sofreu alteração em relação ao último retorno de tributação. É aceita lista de códigos, separados por pipe. | OPERACIONAL | — |
| ICMS_ST_SEVERIDADE | VARCHAR2(1) | Este campo poderá ser utilizado para destacar alterações que provoquem maior impacto no resultado da tributação. O preenchimento indicará o nível de severidade, de menor (zero) até o maior (5). | OPERACIONAL | — |
| ICMS_UF_DEST_CST | VARCHAR2(3) | Código de Situação Tributária. | OPERACIONAL | — |
| ICMS_UF_DEST_ALIQUOTA | VARCHAR2(12) | Alíquota (em %). | OPERACIONAL | — |
| ICMS_UF_DEST_BC_COMPOSICAO | VARCHAR2(3) | Código do indicador da fórmula para determinação da base de cálculo e valor do ICMS. | OPERACIONAL | — |
| ICMS_UF_DEST_BC_COMPOSICAO_FCP | VARCHAR2(3) | Código do indicador da fórmula para determinação da base de cálculo e valor do FCP. | OPERACIONAL | — |
| ICMS_UF_DEST_P_RED_BC | VARCHAR2(12) | Percentual de redução de base de cálculo. | OPERACIONAL | — |
| ICMS_UF_DEST_FCP | VARCHAR2(12) | Percentual do ICMS relativo ao Fundo de Combate à Pobreza (FCP) na UF_destino. | OPERACIONAL | — |
| ICMS_UF_DEST_PERC_PARTILHA_DES | VARCHAR2(12) | Percentual provisório de partilha do ICMS interestadual. | OPERACIONAL | — |
| ICMS_UF_DEST_VALOR_PAUTA | VARCHAR2(18) | Valor da pauta. Valor utilizado para determinação do valor da base de cálculo do imposto. | OPERACIONAL | — |
| ICMS_UF_DEST_UNIDADE_PAUTA | VARCHAR2(3) | Unidade de medida utilizada pela legislação para indicar um valor de pauta específico. | OPERACIONAL | — |
| ICMS_UF_DEST_GENERICO | VARCHAR2(200) | Campo texto destinado ao retorno de uma ou mais informações de interesse do usuário para as quais não haja campo específico no leiaute. Vide Tabela "Campo genérico". | OPERACIONAL | — |
| ICMS_UF_DEST_VIGENCIA_DE | VARCHAR2(20) | Data de início da vigência da tributação. | OPERACIONAL | — |
| ICMS_UF_DEST_VIGENCIA_ATE | VARCHAR2(20) | Data de término da vigência da tributação. Quando estiver vazio indica que está vigente por tempo indeterminado. | OPERACIONAL | — |
| ICMS_UF_DEST_DISPOSITIVO_LEGAL | VARCHAR2(200) | Norma legal que ampara a tributação indicada. | OPERACIONAL | — |
| ICMS_UF_DEST_OBSERVACOES | VARCHAR2(200) | Indicação de um dispositivo legal que traz condições para a aplicação da tributação apresentada. | OPERACIONAL | — |
| CREDITO_ICMS_INDICADOR_CREDITO | VARCHAR2(3) | Indicação se há ou não crédito e forma de sua apropriação. Vide tabela "indicador_credito" | OPERACIONAL | — |
| CREDITO_ICMS_CST_ENTRADA | VARCHAR2(3) | Código de Situação Tributária. | OPERACIONAL | — |
| CREDITO_ICMS_GENERICO | VARCHAR2(200) | Campo texto destinado ao retorno de uma ou mais informações de interesse do usuário para as quais não haja campo específico no leiaute. Vide Tabela "Campo genérico". | OPERACIONAL | — |
| CREDITO_ICMS_VIGENCIA_DE | VARCHAR2(20) | Data de início da vigência da tributação. | OPERACIONAL | — |
| CREDITO_ICMS_VIGENCIA_ATE | VARCHAR2(20) | Data de término da vigência da tributação. Quando estiver vazio indica que está vigente por tempo indeterminado. | OPERACIONAL | — |
| CREDITO_ICMS_DISPOSITIVO_LEGAL | VARCHAR2(200) | Norma legal que ampara a tributação indicada. | OPERACIONAL | — |
| CREDITO_ICMS_OBSERVACOES | VARCHAR2(200) | Indicação de um dispositivo legal que traz condições para a aplicação da tributação apresentada. | OPERACIONAL | — |
| ICMS_ANTECIPACAO_TIPO_ANTECIPA | VARCHAR2(3) | Tipo de antecipação. Vide tabela "tipo_antecipacao". | OPERACIONAL | — |
| ICMS_ANTECIPACAO_ENCERRA_TRIB | VARCHAR2(1) | Encerramento da tributação, sendo: 0 — Não encerra a fase de tributação na entrada;  1 — Encerra a fase de tributação na entrada | OPERACIONAL | — |
| ICMS_ANTECIPACAO_RESPONSAVEL | VARCHAR2(1) | Indicação do responsável pelo recolhimento do imposto antecipado, sendo: D — Responsabilidade do destinatário R — Responsabilidade do remetente | OPERACIONAL | — |
| ICMSANTECIPACAO_BCCOMPOSIFCP | VARCHAR2(3) | Código do indicador da fórmula para determinação da base de cálculo e valor do FCP. | OPERACIONAL | — |
| ICMSANTECIPACAO_PREDBCINTDEST | VARCHAR2(12) | Percentual de redução de base de cálculo da UF de destino da operação. | OPERACIONAL | — |
| ICMSANTECIPACAO_ALIQINTDEST | VARCHAR2(12) | Alíquota interna da UF de destino da operação. Se houver FCP será informado acrescido da alíquota. | OPERACIONAL | — |
| ICMS_ANTECIPACAO_FCP | VARCHAR2(12) | Percentual do ICMS relativo ao Fundo de Combate à Pobreza (FCP) embutido na alíquota (tag aliq_interna_dest) correspondente ao fundo. | OPERACIONAL | — |
| ICMS_ANTECIPACAO_PERC_FIXO | VARCHAR2(12) | Percentual fixo. Utilizado para apuração da base de cálculo do imposto. | OPERACIONAL | — |
| ICMS_ANTECIPACAO_CARGA_MEDIA | VARCHAR2(12) | Percentual utilizado para cálculo da antecipação conforme CNAE destinatário, nas operações destinada ao Mato Grosso. | OPERACIONAL | — |
| ICMS_ANTECIPACAO_MVA | VARCHAR2(12) | Percentual de Margem de Valor Agregado (original). Será utilizado no cálculo da antecipação quando os demais campos mva_ajustado, mva_lista_positiva_ajustado, mva_lista_negativa_ajustado, mva_lista_neutra_ajustado estiverem vazios. | OPERACIONAL | — |
| ICMS_ANTECIPACAO_MVA_AJUSTADO | VARCHAR2(12) | Percentual de Margem de Valor Agregado (ajustado). | OPERACIONAL | — |
| ICMSANTECIPACAO_MVALISTAPOSAJU | VARCHAR2(12) | Percentual de Margem de Valor Agregado de produtos da lista positiva (ajustado). Somente para produtos farmacêuticos e medicamentos. | OPERACIONAL | — |
| ICMSANTECIPACAO_MVALISTANEGAJU | VARCHAR2(12) | Percentual de Margem de Valor Agregado de produtos da lista negativa (ajustado). Somente para produtos farmacêuticos e medicamentos. | OPERACIONAL | — |
| ICMSANTECIPACAO_MVALISTANEUAJU | VARCHAR2(12) | Percentual de Margem de Valor Agregado de produtos da lista neutra (ajustado). Somente para produtos farmacêuticos e medicamentos. | OPERACIONAL | — |
| ICMS_ANTECIPACAO_VALOR_PAUTA | VARCHAR2(20) | Valor da pauta (em R$). Utilizado para base de cálculo do imposto. | OPERACIONAL | — |
| ICMS_ANTECIPACAO_UNIDADE_PAUTA | VARCHAR2(3) | Unidade de medida utilizada pela legislação para indicar um valor de pauta específico. | OPERACIONAL | — |
| ICMS_ANTECIPACAO_GENERICO | VARCHAR2(200) | Campo texto destinado ao retorno de uma ou mais informações de interesse do usuário para as quais não haja campo específico no leiaute. Vide Tabela "Campo genérico". | OPERACIONAL | — |
| ICMS_ANTECIPACAO_VIGENCIA_DE | VARCHAR2(20) | Data de início da vigência da tributação. | OPERACIONAL | — |
| ICMS_ANTECIPACAO_VIGENCIA_ATE | VARCHAR2(20) | Data de término da vigência da tributação. Quando estiver vazio indica que está vigente por tempo indeterminado. | OPERACIONAL | — |
| ICMSANTECIPACAO_DISPOLEGAL | VARCHAR2(200) | Norma legal que ampara a tributação indicada. | OPERACIONAL | — |
| ICMS_ANTECIPACAO_OBSERVACOES | VARCHAR2(200) | Indicação de um dispositivo legal que traz condições para a aplicação da tributação apresentada. | OPERACIONAL | — |
| ICMS_ANTECIPACAO_ESTATISTICA | VARCHAR2(100) | Código indicador do campo que sofreu alteração em relação ao último retorno de tributação. É aceita lista de códigos, separados por pipe. | OPERACIONAL | — |
| ICMS_ANTECIPACAO_SEVERIDADE | VARCHAR2(1) | Este campo poderá ser utilizado para destacar alterações que provoquem maior impacto no resultado da tributação. O preenchimento indicará o nível de severidade, de menor (zero) até o maior (5). | OPERACIONAL | — |
| CREDITOICMSANTECIPACAO_INDCRED | VARCHAR2(3) | Indicação se há ou não crédito e a forma de sua apropriação. Vide tabela "indicador_credito". | OPERACIONAL | — |
| CREDITOICMSANTECIPACAO_CSTENT | VARCHAR2(3) | Código de Situação Tributária. | OPERACIONAL | — |
| CREDITOICMSANTECIPACAO_PERCRED | VARCHAR2(12) | Percentual de crédito a ser apropriado. | OPERACIONAL | — |
| CREDITOICMSANTECIPACAO_GENERIC | VARCHAR2(200) | Campo texto destinado ao retorno de uma ou mais informações de interesse do usuário para quais não haja campo específico no leiaute. Vide Tabela "Campo generico". | OPERACIONAL | — |
| CREDITOICMSANTECIPACAO_VIGDE | VARCHAR2(20) | Data de início da vigência da tributação. | OPERACIONAL | — |
| CREDITOICMSANTECIPACAO_VIGATE | VARCHAR2(20) | Data de término da vigência da tributação. Quando estiver vazio indica que está vigente por tempo indeterminado. | OPERACIONAL | — |
| CREDITOICMSANTECIPACAO_DISPLEG | VARCHAR2(200) | Norma legal que ampara a tributação indicada. | OPERACIONAL | — |
| CREDITOICMSANTECIPACAO_OBS | VARCHAR2(200) | Indicação de mensagem e/ou de dispositivo legal que traz condições para a aplicação da tributação apresentada. | OPERACIONAL | — |
| IPI_CST | VARCHAR2(3) | Código de Situação Tributária. | OPERACIONAL | — |
| IPI_CENQ | VARCHAR2(3) | Código de Enquadramento Legal do IPI. | OPERACIONAL | — |
| IPI_BC_COMPOSICAO | VARCHAR2(3) | Base de cálculo composição. Vide tabela "bc_composicao". | OPERACIONAL | — |
| IPI_P_RED_BC | VARCHAR2(12) | Percentual de redução de base de cálculo. | OPERACIONAL | — |
| IPI_P_RED_ALIQ | VARCHAR2(12) | Percentual de redução de alíquota. | OPERACIONAL | — |
| IPI_ALIQUOTA | VARCHAR2(12) | Alíquota (em %). | OPERACIONAL | — |
| IPI_VALOR_POR_UNID_TRIB | VARCHAR2(20) | Valor por unidade tributável (em R$). Utilizado para base de cálculo do imposto. | OPERACIONAL | — |
| IPI_P_RED_VAL_IMP | VARCHAR2(12) | Percentual de redução do valor do imposto. | OPERACIONAL | — |
| IPI_GENERICO | VARCHAR2(200) | Campo texto destinado ao retorno de uma ou mais informações de interesse do usuário para as quais não haja campo específico no leiaute. Vide Tabela "Campo generico". | OPERACIONAL | — |
| IPI_VIGENCIA_DE | VARCHAR2(20) | Data de início da vigência da tributação. | OPERACIONAL | — |
| IPI_VIGENCIA_ATE | VARCHAR2(20) | Data de término da vigência da tributação. Quando estiver vazio indica que está vigente por tempo indeterminado. | OPERACIONAL | — |
| IPI_DISPOSITIVO_LEGAL | VARCHAR2(200) | Norma legal que ampara a tributação indicada. | OPERACIONAL | — |
| IPI_OBSERVACOES | VARCHAR2(200) | Indicação de um dispositivo legal que traz condições para a aplicação da tributação apresentada. | OPERACIONAL | — |
| IPI_INF_ADICIONAIS | VARCHAR2(200) | Expressão obrigatória a constar no documento fiscal em decorrência do dispositivo legal da tributação apresentada. | OPERACIONAL | — |
| IPI_ESTATISTICA | VARCHAR2(100) | Código indicador do campo que sofreu a alteração em relação ao último retorno de tributação. É aceita lista de códigos, separados por pipe. Vide tabela "Códigos do campo estatística". | OPERACIONAL | — |
| IPI_SEVERIDADE | VARCHAR2(1) | Este campo poderá ser utilizado para destacar alterações que provoquem maior impacto no resultado da tributação. O preenchimento indicará o nível de severidade, de menor (zero) até o maior (5) | OPERACIONAL | — |
| CREDITO_IPI_INDICADOR_CREDITO | VARCHAR2(3) | Indicação se há ou não crédito e a forma de sua apropriação. Vide tabela "indicador_credito". | OPERACIONAL | — |
| CREDITO_IPI_CST_ENTRADA | VARCHAR2(3) | Código de Situação Tributária. | OPERACIONAL | — |
| CREDITO_IPI_PERCENTUAL_CREDITO | VARCHAR2(12) | Percentual de crédito a ser apropriado. | OPERACIONAL | — |
| CREDITO_IPI_GENERICO | VARCHAR2(12) | Campo texto destinado ao retorno de uma ou mais informações de interesse do usuário para as quais não haja campo específico no leiaute. Vide Tabela "Campo genérico". | OPERACIONAL | — |
| CREDITO_IPI_VIGENCIA_DE | VARCHAR2(20) | Data de início da vigência da tributação. | OPERACIONAL | — |
| CREDITO_IPI_VIGENCIA_ATE | VARCHAR2(20) | Data de término da vigência da tributação. Quando estiver vazio indica que está vigente por tempo indeterminado. | OPERACIONAL | — |
| CREDITO_IPI_DISPOSITIVO_LEGAL | VARCHAR2(200) | Norma legal que ampara a tributação indicada. | OPERACIONAL | — |
| CREDITO_IPI_OBSERVACOES | VARCHAR2(200) | Indicação de um dispositivo legal que traz condições para a aplicação da tributação apresentada. | OPERACIONAL | — |
| PIS_CST | VARCHAR2(3) | Código de Situação Tributária. | OPERACIONAL | — |
| PIS_BC_COMPOSICAO | VARCHAR2(3) | Base de cálculo composição. Vide tabela "bc_composicao". | OPERACIONAL | — |
| PIS_P_RED_BC | VARCHAR2(12) | Percentual de redução de base de cálculo. | OPERACIONAL | — |
| PIS_ALIQUOTA | VARCHAR2(12) | Alíquota (em %). | OPERACIONAL | — |
| PIS_ALIQUOTA_ESPECIFICA | VARCHAR2(18) | Alíquota específica (em R$). Utilizado para cálculo da contribuição. | OPERACIONAL | — |
| PIS_GENERICO | VARCHAR2(200) | Campo texto destinado ao retorno de uma ou mais informações de interesse do usuário para as quais não haja campo específico no leiaute. Vide Tabela "Campo genérico". | OPERACIONAL | — |
| PIS_VIGENCIA_DE | VARCHAR2(20) | Data de início da vigência da tributação. | OPERACIONAL | — |
| PIS_VIGENCIA_ATE | VARCHAR2(20) | Data de término da vigência da tributação. Quando estiver vazio indica que está vigente por tempo indeterminado. | OPERACIONAL | — |
| PIS_DISPOSITIVO_LEGAL | VARCHAR2(200) | Norma legal que ampara a tributação indicada. | OPERACIONAL | — |
| PIS_OBSERVACOES | VARCHAR2(200) | Indicação de um dispositivo legal que traz condições para a aplicação da tributação apresentada. | OPERACIONAL | — |
| PIS_INF_ADICIONAIS | VARCHAR2(200) | Expressão obrigatória a constar no documento fiscal em decorrência do dispositivo legal da tributação apresentada. | OPERACIONAL | — |
| PIS_CODIGO_NATUREZA_RECEITA | VARCHAR2(3) | Código da natureza da receita. Tabelas disponíveis no site: www.receita.fazenda.gov.br, no menu "Projetos", "EFD-Contribuições", "Tabelas de códigos". | OPERACIONAL | — |
| PIS_ESTATISTICA | VARCHAR2(100) | Código indicador do campo que sofreu alteração em relação ao último retorno de tributação. É aceita a lista de códigos, separados por pipe. | OPERACIONAL | — |
| PIS_SEVERIDADE | VARCHAR2(1) | Este campo poderá ser utilizado para destacar alterações que provoquem maior impacto no resultado da tributação. O preenchimento indicará o nível de severidade, de menos (zero) até o maior (5). | OPERACIONAL | — |
| CREDITO_PIS_INDICADOR_CREDITO | VARCHAR2(3) | Indicação se há ou não crédito e a forma de sua apropriação. Vide tabela "indicador_credito". | OPERACIONAL | — |
| CREDITO_PIS_CST_ENTRADA | VARCHAR2(3) | Código de Situação Tributária. | OPERACIONAL | — |
| CREDITO_PIS_PERCENTUAL_CREDITO | VARCHAR2(12) | Percentual de crédito a ser apropriado. | OPERACIONAL | — |
| CREDITO_PIS_GENERICO | VARCHAR2(200) | Campo texto destinado ao retorno de uma ou mais informações de interesse do usuário para as quais não haja campo específico no leiaute. Vide Tabela "Campo genérico". | OPERACIONAL | — |
| CREDITO_PIS_VIGENCIA_DE | VARCHAR2(20) | Data de início da vigência da tributação. | OPERACIONAL | — |
| CREDITO_PIS_VIGENCIA_ATE | VARCHAR2(20) | Data de término da vigência da tributação. Quando estiver vazio indica que está vigente por tempo indeterminado. | OPERACIONAL | — |
| CREDITO_PIS_DISPOSITIVO_LEGAL | VARCHAR2(200) | Norma legal que ampara a tributação indicada. | OPERACIONAL | — |
| CREDITO_PIS_OBSERVACOES | VARCHAR2(200) | Indicação de um dispositivo legal que traz condições para a aplicação da tributação apresentada. | OPERACIONAL | — |
| COFINS_CST | VARCHAR2(3) | Código de Situação Tributária. | OPERACIONAL | — |
| COFINS_BC_COMPOSICAO | VARCHAR2(3) | Base de cálculo composição. Vide tabela "bc_composicao". | OPERACIONAL | — |
| COFINS_P_RED_BC | VARCHAR2(12) | Percentual de redução de base de cálculo. | OPERACIONAL | — |
| COFINS_ALIQUOTA | VARCHAR2(12) | Alíquota (em %). | OPERACIONAL | — |
| COFINS_ALIQUOTA_ESPECIFICA | VARCHAR2(18) | Alíquota específica (em R$). Utilizado para cálculo da contribuição. | OPERACIONAL | — |
| COFINS_GENERICO | VARCHAR2(200) | Campo texto destinado ao retorno de uma ou mais informações de interesse do usuário para as quais não haja campo específico no leiaute. Vide Tabela "Campo genérico". | OPERACIONAL | — |
| COFINS_VIGENCIA_DE | VARCHAR2(20) | Data de início da vigência da tributação. | OPERACIONAL | — |
| COFINS_VIGENCIA_ATE | VARCHAR2(20) | Data de término da vigência da tributação. Quando estiver vazio indica que está vigente por tempo indeterminado. | OPERACIONAL | — |
| COFINS_DISPOSITIVO_LEGAL | VARCHAR2(200) | Norma legal que ampara a tributação indicada. | OPERACIONAL | — |
| COFINS_OBSERVACOES | VARCHAR2(200) | Indicação de um dispositivo legal que traz condições para a aplicação da tributação apresentada. | OPERACIONAL | — |
| COFINS_INF_ADICIONAIS | VARCHAR2(200) | Expressão obrigatória a constar no documento fiscal em decorrência do dispositivo legal da tributação apresentada. | OPERACIONAL | — |
| COFINS_CODIGO_NATUREZA_RECEITA | VARCHAR2(3) | Código da natureza da receita. Tabelas disponíveis no site: www.receita.fazenda.golv.br, no menu "Projetos", "EFD-Contribuições", "Tabelas de códigos". | OPERACIONAL | — |
| COFINS_ESTATISTICA | VARCHAR2(100) | Código indicador do campo que sofreu alteração em relação ao último retorno de tributação. É aceita lista de códigos, separados por pipe. | OPERACIONAL | — |
| COFINS_SEVERIDADE | VARCHAR2(1) | Este campo poderá ser utilizado para destacar alterações que provoquem maior impacto no resultado de tributação. O preenchimento indicará o nível de severidade, de menor (zero) até o maior (5). | OPERACIONAL | — |
| CREDITOCOFINS_INDICADORCREDITO | VARCHAR2(3) | Indicação se há ou não crédito e a forma de sua apropriação. Vide tabela "indicador_credito". | OPERACIONAL | — |
| CREDITO_COFINS_CST_ENTRADA | VARCHAR2(3) | Código de Situação Tributária. | OPERACIONAL | — |
| CREDITOCOFINS_PERCREDITO | VARCHAR2(12) | Percentual de crédito a ser apropriado. | OPERACIONAL | — |
| CREDITO_COFINS_GENERICO | VARCHAR2(200) | Campo texto destinado ao retorno de uma ou mais informações de interesse do usuário para as quais não haja campo específico no leiaute. Vide Tabela "Campo genérico". | OPERACIONAL | — |
| CREDITO_COFINS_VIGENCIA_DE | VARCHAR2(20) | Data de início da vigência da tributação. | OPERACIONAL | — |
| CREDITO_COFINS_VIGENCIA_ATE | VARCHAR2(20) | Data de término da vigência da tributação. Quando estiver vazio indica que está vigente por tempo indeterminado. | OPERACIONAL | — |
| CREDITOCOFINS_DISPOSITIVOLEGAL | VARCHAR2(200) | Norma legal que ampara a tributação indicada. | OPERACIONAL | — |
| CREDITO_COFINS_OBSERVACOES | VARCHAR2(200) | Indicação de um dispositivo legal que traz condições para a aplicação da tributação apresentada. | OPERACIONAL | — |
| DT_INSERT | DATE | Data de inserção do registro | OPERACIONAL | — |
| DT_UPDATE | DATE | Data de atualização do registro | OPERACIONAL | — |
| ICMS_ST_MVA_AJUSTADO | VARCHAR2(12) | VALOR SUBST TRIB. MVA AJUSTADO | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
