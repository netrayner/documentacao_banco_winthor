# 📊 Tabela: PCIMPORTTRIBUT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID_CENARIO | VARCHAR2(20) | Código do cenário cadastrado na SYSTAX | OPERACIONAL | — |
| ID_CEN_PRINC | VARCHAR2(10) | Código do cenário cadastrado principal | OPERACIONAL | — |
| APELIDO | VARCHAR2(200) | Nome dado ao cenário | OPERACIONAL | — |
| DIAS_FUT | VARCHAR2(3) | Indicar a quantidade de dias futuros a ser analisada a legislação | OPERACIONAL | — |
| GRP_PROD | VARCHAR2(50) | Nome do grupo de produtos | OPERACIONAL | — |
| UF_ORIGEM | VARCHAR2(2) | UF de origem da mercadoria | OPERACIONAL | — |
| UF_DESTINO | VARCHAR2(2) | UF de destino da mercadoria | OPERACIONAL | — |
| ORIGEM | VARCHAR2(50) | Código do perfil do estabelecimento remetente da operação | OPERACIONAL | — |
| DESTINACAO | VARCHAR2(50) | Código do perfil do estabelecimento destinatário da operação | OPERACIONAL | — |
| COD_NATOP | VARCHAR2(10) | Código da natureza de operação | OPERACIONAL | — |
| MUN_ORIG | VARCHAR2(10) | Código de Município de origem da operação | OPERACIONAL | — |
| MUN_DEST | VARCHAR2(10) | Código de Município de destino da operação | OPERACIONAL | — |
| CNAE_DEST | VARCHAR2(50) | Código CNAE do destinatário | OPERACIONAL | — |
| ENT_SAI | VARCHAR2(10) | 1-Entrada 2-Devolução de Entradas 3-Saídas | OPERACIONAL | — |
| FINALIDADE | VARCHAR2(100) | Finalidade | OPERACIONAL | — |
| COD_PROD | VARCHAR2(120) | Código do produto | OPERACIONAL | — |
| MAT_DESC | VARCHAR2(250) | Descrição do material | OPERACIONAL | — |
| MAT_NCM | VARCHAR2(16) | Nomenclatura comum do Mercosul | OPERACIONAL | — |
| MAT_EX_TIPI | VARCHAR2(10) | Nomenclatura comum do Mercosul (Exceção) | OPERACIONAL | — |
| MAT_CEAN | VARCHAR2(20) | Código EAN | OPERACIONAL | — |
| ID_ORIGEM | NUMBER | 1 - Cadastro feito pela Systax 2 - Cadastro feito pelo usuário do Cockpit | OPERACIONAL | — |
| CFOP | VARCHAR2(10) | CFOP | OPERACIONAL | — |
| CFOP_ENTRADA | VARCHAR2(4) | CFOP de Entrada | OPERACIONAL | — |
| CEST | VARCHAR2(10) | Código Especificador da Substituição Tributária | OPERACIONAL | — |
| ICMS_CST | VARCHAR2(3) | Código de Situação Tributária. Ex: 00, 10, 40, 60 | OPERACIONAL | — |
| ICMS_BC_COMP | NUMBER | Base de cálculo composição | OPERACIONAL | — |
| ICMS_P_RED_BC | VARCHAR2(20) | Percentual de redução de base de cálculo | OPERACIONAL | — |
| ICMS_P_DIF | VARCHAR2(20) | Percentual do imposto diferido | OPERACIONAL | — |
| ICMS_ALIQ | VARCHAR2(20) | Alíquota de ICMS (em %). Ex: 5.00 | OPERACIONAL | — |
| ICMS_ALIQ_DESON | VARCHAR2(20) | Alíquota (em %), incidente caso a operação fosse tributada (campo vICMSDeson da NF-e). Ex: 5.00 | OPERACIONAL | — |
| ICMS_VLR_PAUTA | VARCHAR2(20) | Valor da pauta. Valor utilizado para base de cálculo do imposto. Ex: 100.00 | OPERACIONAL | — |
| ICMS_UNID_PAUTA | VARCHAR2(5) | Finalidade | OPERACIONAL | — |
| ICMS_DIF_ALIQ_NC | VARCHAR2(20) | Perc.de dif.de alíq.Informação relativa operação interest.destinada a Cons.Final-Protocolo ICMS nº21/2011 | OPERACIONAL | — |
| ICMS_VIG_DE | DATE | Data de início da vigência da tributação | OPERACIONAL | — |
| ICMS_VIG_ATE | DATE | Data de término da vigência da tributação | OPERACIONAL | — |
| ICMS_MOT_DESON | NUMBER | Motivo de desoneração | OPERACIONAL | — |
| ICMS_DISPLEG | VARCHAR2(900) | Norma legal que ampara a tributação indicada | OPERACIONAL | — |
| ICMS_OBS | VARCHAR2(900) | Indicação de um dispositivo legal que traz condições para a aplicação da tributação apresentada | OPERACIONAL | — |
| ICMS_INF_ADIC | VARCHAR2(900) | Expressão obrigatória a constar no doc.fiscal em decorrência do dispositivo legal da tribut.apresentada | OPERACIONAL | — |
| ICMS_GENE | VARCHAR2(400) | Campo texto destinado ao retorno (informações separadas por ";") | OPERACIONAL | — |
| ICMS_FCP | VARCHAR2(20) | FCP - Fundo Combate Pobreza | OPERACIONAL | — |
| MOT_CODI_ICMS | NUMBER | Código do Motivo da rejeição do ICMS | OPERACIONAL | — |
| IMP_JUST_ICMS | VARCHAR2(500) | Justificativa da rejeição dp ICMS | OPERACIONAL | — |
| ICMS_ST_BC_COMP | NUMBER | Base de cálculo composição | OPERACIONAL | — |
| ICMS_ST_P_RED_BC | VARCHAR2(20) | Percentual de redução de base de cálculo (ST) | OPERACIONAL | — |
| ICMS_ST_ALIQ | VARCHAR2(20) | Alíquota (em %) | OPERACIONAL | — |
| ICMS_ST_CRG_MED | VARCHAR2(20) | Perc.utilizado para o cálculo (ST). Esse perc.é informado apenas nos casos de mercadoria destinada ao MT | OPERACIONAL | — |
| ICMS_ST_MVA | VARCHAR2(20) | Percentual de Margem de Valor Agregado (original) | OPERACIONAL | — |
| ICMS_ST_MVA_AJ | VARCHAR2(20) | Percentual de Margem de Valor Agregado (ajustado) | OPERACIONAL | — |
| ICMS_ST_MVA_POS | VARCHAR2(20) | Percentual de Margem de Valor Agregado de produtos da lista positiva (ajustado) | OPERACIONAL | — |
| ICMS_ST_MVA_NEG | VARCHAR2(20) | Percentual de Margem de Valor Agregado de produtos da lista negativa (ajustado) | OPERACIONAL | — |
| ICMS_ST_MVA_NEUT | VARCHAR2(20) | Percentual de Margem de Valor Agregado de produtos da lista neutra (ajustado) | OPERACIONAL | — |
| ICMS_ST_VLR_PAUT | VARCHAR2(20) | Valor da pauta (em R$). Utilizado para base de cálculo do imposto | OPERACIONAL | — |
| ICMS_ST_UND_PAUT | VARCHAR2(6) | Unidade de medida utilizada pela legislação para indicar um valor de pauta específico. Ex: Kg, L, m | OPERACIONAL | — |
| ICMS_ST_VIG_DE | DATE | Data de início da vigência da tributação | OPERACIONAL | — |
| ICMS_ST_VIG_ATE | DATE | Data término da vigência da tribut.Qdo campo estiver vazio indica que está vigente por tempo indeterminado | OPERACIONAL | — |
| ICMS_ST_DISPLEG | VARCHAR2(900) | Norma legal que ampara a tributação indicada | OPERACIONAL | — |
| ICMS_ST_OBS | VARCHAR2(900) | Indicação de um dispositivo legal que traz condições para a aplicação da tributação apresentada | OPERACIONAL | — |
| ICMS_ST_GENE | VARCHAR2(400) | Campo texto destinado ao retorno (informações separadas por ";") | OPERACIONAL | — |
| ICMS_ST_FCP | VARCHAR2(20) | FCP ICMS ST | OPERACIONAL | — |
| ICMS_UFDEST_CST | VARCHAR2(3) | CST da UF de destino | OPERACIONAL | — |
| ICMS_UFDEST_BC_COMP | NUMBER | Base de cálculo composição | OPERACIONAL | — |
| ICMS_UFDEST_P_RED_BC | VARCHAR2(20) | Percentual de redução de base de cálculo | OPERACIONAL | — |
| ICMS_UFDEST_VLR_PAUTA | VARCHAR2(20) | Valor da pauta. Valor utilizado para base de cálculo do imposto | OPERACIONAL | — |
| ICMS_UFDEST_UNID_PAUTA | VARCHAR2(20) | Unidade de medida utilizada pela legislação para indicar um valor de pauta específico | OPERACIONAL | — |
| ICMS_UFDEST_ALIQ_ID | VARCHAR2(20) | Carga tributária efetiva da UF de destino | OPERACIONAL | — |
| ICMS_UFDEST_FCP | VARCHAR2(20) | FCP da UF de destino | OPERACIONAL | — |
| ICMS_UFDEST_PERC_PD | VARCHAR2(20) | Percentual de partilha UF de destino | OPERACIONAL | — |
| ICMS_UFDEST_VIG_DE | DATE | Data de início da vigência | OPERACIONAL | — |
| ICMS_UFDEST_VIG_ATE | DATE | Data de término da vigência | OPERACIONAL | — |
| ICMS_UFDEST_DISPLEG | VARCHAR2(900) | Norma legal que ampara a tributação indicada | OPERACIONAL | — |
| ICMS_UFDEST_OBS | VARCHAR2(900) | Observação da UF de destino | OPERACIONAL | — |
| ICMS_UFDEST_GENE | VARCHAR2(400) | Campo texto destinado ao retorno (informações separadas por ";") | OPERACIONAL | — |
| CRED_ICMS_IND_CRED | NUMBER | Indicação se há ou não crédito e a forma de sua apropriação | OPERACIONAL | — |
| CRED_ICMS_CST_ENTR | VARCHAR2(20) | Código de Situação Tributária. Ex: 70, 71, 72 | OPERACIONAL | — |
| CRED_ICMS_PERC_CRED | VARCHAR2(20) | Percentual de crédito a ser apropriado. Somente será preenchido quando o crédito não for integral | OPERACIONAL | — |
| CRED_ICMS_VIG_DE | DATE | Data de início da vigência da tributação. Ex: 01/01/2010 | OPERACIONAL | — |
| CRED_ICMS_VIG_ATE | DATE | Data término da vigência da tribut.Qdo campo estiver vazio indica que está vigente por tempo indeterminado | OPERACIONAL | — |
| CRED_ICMS_DISPLEG | VARCHAR2(900) | Norma legal que ampara a apropriação do crédito indicada | OPERACIONAL | — |
| CRED_ICMS_OBS | VARCHAR2(900) | Indicação de um dispositivo legal que traz condições para a apropriação do crédito indicada | OPERACIONAL | — |
| CRED_ICMS_GENE | VARCHAR2(400) | Campo texto destinado ao retorno (informações separadas por ";") | OPERACIONAL | — |
| ICMS_ANT_TP_ANT | VARCHAR2(20) | 0-Não tem antec.1-Dif.alíq.2-Substit.trib.5-Perc.fixo 8-MVA/perc.fixo 11-Dif.alíq.,c/acrésc.30% na BC 12-Pauta Fiscal 13-Pauta Fiscal,c/crédito | OPERACIONAL | — |
| ICMS_ANT_ENC_TR | VARCHAR2(20) | Encerr.tributação: 0-Não encerra a fase de tribut.na entrada 1-Encerra a fase de tribut.entrada | OPERACIONAL | — |
| ICMS_ANT_RESP | VARCHAR2(100) | Indicação do resp.pelo rec.do imposto antecipado: D-Responsab.do destinatário R-Resp.do remetente | OPERACIONAL | — |
| ICMS_ANT_P_REDBC | VARCHAR2(50) | Percentual da redução da base de cálculo da UF de destino da operação | OPERACIONAL | — |
| ICMS_ANT_ALIQ | VARCHAR2(20) | Alíquota interna da UF de destino da operação | OPERACIONAL | — |
| ICMS_ANT_PERC_FX | VARCHAR2(20) | Percentual fixo. Utilizado para apuração da base de cálculo do imposto | OPERACIONAL | — |
| ICMS_ANT_MVA | VARCHAR2(20) | Percentual de Margem de Valor Agregado (original) | OPERACIONAL | — |
| ICMS_ANT_MVA_AJ | VARCHAR2(20) | Percentual de Margem de Valor Agregado (ajustado) | OPERACIONAL | — |
| ICMS_ANT_MVA_POS | VARCHAR2(20) | Percentual de Margem de Valor Agregado de produtos da lista positiva (ajustado) | OPERACIONAL | — |
| ICMS_ANT_MVA_NEG | VARCHAR2(20) | Percentual de Margem de Valor Agregado de produtos da lista negativa (ajustado) | OPERACIONAL | — |
| ICMS_ANT_MVA_NEU | VARCHAR2(20) | Percentual de Margem de Valor Agregado de produtos da lista neutra (ajustado) | OPERACIONAL | — |
| ICMS_ANT_VLR_PAU | VARCHAR2(20) | Valor da pauta. Valor utilizado para base de cálculo do imposto | OPERACIONAL | — |
| ICMS_ANT_UN_PAUT | VARCHAR2(5) | Unidade tributável. Unid.medida utiliz.pela legislação p/indicar 1 valor de pauta específico.Ex:Kg,L,m | OPERACIONAL | — |
| ICMS_ANT_VIG_DE | DATE | Data de início da vigência da tributação | OPERACIONAL | — |
| ICMS_ANT_VIG_ATE | DATE | Data de término da vigência da tribut.,Qdo o campo estiver vazio indica que está vigente por tempo indeterminado | OPERACIONAL | — |
| ICMS_ANT_DISPLEG | VARCHAR2(900) | Norma legal que ampara a tributação indicada | OPERACIONAL | — |
| ICMS_ANT_OBS | VARCHAR2(900) | Indicação de um dispositivo legal que traz condições para a aplicação da tribut.apresentada | OPERACIONAL | — |
| ICMS_ANT_GENE | VARCHAR2(400) | Campo texto destinado ao retorno (informações separadas por ";") | OPERACIONAL | — |
| ICMS_ANT_FCP | VARCHAR2(20) | FCP ICMS ANTECIPAÇÃO | OPERACIONAL | — |
| CRED_ANT_IND_CRED | NUMBER | Indicação se há ou não crédito e a forma de sua apropriação | OPERACIONAL | — |
| CRED_ANT_CST_ENTR | VARCHAR2(20) | Código de Situação Tributária. Ex: 01, 02, 03 | OPERACIONAL | — |
| CRED_ANT_PERC_CRED | VARCHAR2(20) | Perc.de créd.a ser apropriado. Somente será preenchido qdo o créd.não for integral | OPERACIONAL | — |
| CRED_ANT_VIG_DE | DATE | Data de início da vigência da tributação. Ex: 01/01/2010 | OPERACIONAL | — |
| CRED_ANT_VIG_ATE | DATE | Data de término da vigência da trib..Qdo o campo estiver vazio indica que está vigente p/tempo indeterminado | OPERACIONAL | — |
| CRED_ANT_DISPLEG | VARCHAR2(900) | Norma legal que ampara a apropriação do crédito indicada | OPERACIONAL | — |
| CRED_ANT_OBS | VARCHAR2(900) | Indicação de um dispositivo legal que traz condições para a apropriação do crédito indicada | OPERACIONAL | — |
| CRED_ANT_GENE | VARCHAR2(400) | Campo texto destinado ao retorno (informações separadas por ";") | OPERACIONAL | — |
| IPI_CST | VARCHAR2(3) | Código de Situação Tributária. Ex: 50, 52, 54 | OPERACIONAL | — |
| IPI_BC_COMP | NUMBER | Base de cálculo composição | OPERACIONAL | — |
| IPI_P_RED_BC | VARCHAR2(20) | Percentual de redução de base de cálculo | OPERACIONAL | — |
| IPI_P_RED_ALIQ | VARCHAR2(20) | Percentual de redução de alíquota | OPERACIONAL | — |
| IPI_ALIQ | VARCHAR2(20) | Alíquota de IPI (em %) | OPERACIONAL | — |
| IPI_VLR_UN_TRIB | VARCHAR2(20) | Valor por unidade tributável (em R$). Utilizado para base de cálculo do imposto | OPERACIONAL | — |
| IPI_P_RED_VALIMP | VARCHAR2(20) | Percentual da redução do valor do imposto | OPERACIONAL | — |
| IPI_VIG_DE | DATE | Data de início da vigência da tributação | OPERACIONAL | — |
| IPI_VIG_ATE | DATE | Data de término da vigência da trib.Qdo o campo estiver vazio indica que está vigente p/tempo indeterminado | OPERACIONAL | — |
| IPI_DISPLEG | VARCHAR2(900) | Norma legal que ampara a tributação indicada | OPERACIONAL | — |
| IPI_OBS | VARCHAR2(900) | Indicação de um dispositivo legal que traz condições p/a aplicação da trib.apresentada | OPERACIONAL | — |
| IPI_INF_ADIC | VARCHAR2(900) | Informações adicionais | OPERACIONAL | — |
| IPI_GENE | VARCHAR2(400) | Campo texto destinado ao retorno (informações separadas por ";") | OPERACIONAL | — |
| IPI_CENQ | VARCHAR2(3) | Código do Enquadramento Legal | OPERACIONAL | — |
| MOT_CODI_IPI | NUMBER | Código do Motivo da rejeição do IPI | OPERACIONAL | — |
| IMP_JUST_IPI | VARCHAR2(500) | Justificativa da rejeição do IPI | OPERACIONAL | — |
| CRED_IPI_IND_CRED | NUMBER | Indicação se há ou não crédito e a forma de sua apropriação | OPERACIONAL | — |
| CRED_IPI_CST_ENTR | VARCHAR2(20) | Código de Situação Tributária. Ex: 01, 02, 03 | OPERACIONAL | — |
| CRED_IPI_PERC_CRED | VARCHAR2(20) | Perc.de créd.a ser apropriado.Somente será preenchido qdo o créd.não for integral | OPERACIONAL | — |
| CRED_IPI_VIG_DE | DATE | Data de início da vigência da tributação. Ex: 01/01/2010 | OPERACIONAL | — |
| CRED_IPI_VIG_ATE | DATE | Data de término da vigência da trib.Qdo o campo estiver vazio indica que está vigente p/tempo indeterminado | OPERACIONAL | — |
| CRED_IPI_DISPLEG | VARCHAR2(900) | Norma legal que ampara a apropriação do crédito indicada | OPERACIONAL | — |
| CRED_IPI_OBS | VARCHAR2(900) | Indicação de um dispositivo legal que traz condições p/a apropriação do créd.indicada | OPERACIONAL | — |
| CRED_IPI_GENE | VARCHAR2(400) | Campo texto destinado ao retorno (informações separadas por ";") | OPERACIONAL | — |
| PIS_CST | VARCHAR2(3) | Código de Situação Tributária | OPERACIONAL | — |
| PIS_BC_COMP | NUMBER | Base de cálculo composição | OPERACIONAL | — |
| PIS_P_RED_BC | VARCHAR2(20) | Percentual de redução de base de cálculo | OPERACIONAL | — |
| PIS_ALIQ | VARCHAR2(20) | Alíquota de PIS (em %) | OPERACIONAL | — |
| PIS_ALIQ_ESP | VARCHAR2(20) | Alíquota específica (em R$). Valor utilizado para cálculo da contribuição | OPERACIONAL | — |
| PIS_VIG_DE | DATE | Data de início da vigência da tributação | OPERACIONAL | — |
| PIS_VIG_ATE | DATE | Data de término da vigência da tribut.Qdo o campo estiver vazio indica que está vigente p/tempo indeterminado | OPERACIONAL | — |
| PIS_DISPLEG | VARCHAR2(900) | Norma legal que ampara a tributação indicada | OPERACIONAL | — |
| PIS_OBS | VARCHAR2(900) | Indicação de 1 dispositivo legal que traz condições p/a aplicação da trib.apresentada | OPERACIONAL | — |
| PIS_INF_ADIC | VARCHAR2(900) | Informações adicionais | OPERACIONAL | — |
| PIS_COD_NAT_REC | VARCHAR2(20) | Código da natureza da receita | OPERACIONAL | — |
| PIS_GENE | VARCHAR2(400) | Campo texto destinado ao retorno (informações separadas por ";") | OPERACIONAL | — |
| MOT_CODI_PIS_COF | NUMBER | Código do Motivo da rejeição do PIS/COFINS | OPERACIONAL | — |
| IMP_JUST_PIS_COF | VARCHAR2(500) | Justificativa da rejeição do PIS/COFINS | OPERACIONAL | — |
| CRED_PIS_IND_CRED | NUMBER | Indicação se há ou não crédito e a forma de sua apropriação | OPERACIONAL | — |
| CRED_PIS_CST_ENTR | VARCHAR2(20) | Código de Situação Tributária. Ex: 01, 02, 03 | OPERACIONAL | — |
| CRED_PIS_PERC_CRED | VARCHAR2(20) | Perc.de créd.a ser apropriado.Somente será preenchido qdo o créd.não for integral | OPERACIONAL | — |
| CRED_PIS_VIG_DE | DATE | Data de início da vigência da tributação. Ex: 01/01/2010 | OPERACIONAL | — |
| CRED_PIS_VIG_ATE | DATE | Data de término da vigência da trib.Qdo o campo estiver vazio indica que está vigente p/tempo indeterminado | OPERACIONAL | — |
| CRED_PIS_DISPLEG | VARCHAR2(900) | Norma legal que ampara a apropriação do crédito indicada | OPERACIONAL | — |
| CRED_PIS_OBS | VARCHAR2(900) | Indicação de um dispositivo legal que traz condições p/a apropriação do crédito indicada | OPERACIONAL | — |
| CRED_PIS_GENE | VARCHAR2(900) | Campo texto destinado ao retorno (informações separadas por ";") | OPERACIONAL | — |
| COFINS_CST | VARCHAR2(3) | Código de Situação Tributária | OPERACIONAL | — |
| COFINS_BC_COMP | NUMBER | Base de cálculo composição | OPERACIONAL | — |
| COFINS_P_RED_BC | VARCHAR2(20) | Percentual de redução de base de cálculo | OPERACIONAL | — |
| COFINS_ALIQ | VARCHAR2(20) | Alíquota de COFINS (em %) | OPERACIONAL | — |
| COFINS_ALIQ_ESP | VARCHAR2(20) | Alíq.específica (em R$).Valor utilizado para cálc.da contribuição | OPERACIONAL | — |
| COFINS_VIG_DE | DATE | Data de início da vigência da tributação | OPERACIONAL | — |
| COFINS_VIG_ATE | DATE | Data de término da vigência da tributação | OPERACIONAL | — |
| COFINS_DISPLEG | VARCHAR2(900) | Norma legal que ampara a tributação indicada | OPERACIONAL | — |
| COFINS_OBS | VARCHAR2(900) | Indicação de um dispositivo legal que traz condições p/a aplicação da tribut.apresentada | OPERACIONAL | — |
| COFINS_INF_ADIC | VARCHAR2(900) | Informações adicionais | OPERACIONAL | — |
| COFINS_COD_NAT_REC | VARCHAR2(20) | Código da natureza da receita | OPERACIONAL | — |
| COFINS_GENE | VARCHAR2(400) | Campo texto destinado ao retorno (informações separadas por ";") | OPERACIONAL | — |
| CRED_COF_IND_CRED | NUMBER | Indicação se há ou não crédito e a forma de sua apropriação | OPERACIONAL | — |
| CRED_COF_CST_ENTR | VARCHAR2(20) | Código de Situação Tributária. Ex: 01, 02, 03 | OPERACIONAL | — |
| CRED_COF_PERC_CRED | VARCHAR2(20) | Perc.de créd.a ser apropriado.Somente será preenchido quando o créd.não for integral | OPERACIONAL | — |
| CRED_COF_VIG_DE | DATE | Data de início da vigência da tributação. Ex: 01/01/2010 | OPERACIONAL | — |
| CRED_COF_VIG_ATE | DATE | Data de término da vigência da trib.Qdo o campo estiver vazio indica que está vigente p/tempo indeterminado | OPERACIONAL | — |
| CRED_COF_DISPLEG | VARCHAR2(900) | Norma legal que ampara a apropriação do crédito indicada | OPERACIONAL | — |
| CRED_COF_OBS | VARCHAR2(900) | Indicação de um dispositivo legal que traz condições para a apropriação do créd.indicada | OPERACIONAL | — |
| CRED_COF_GENE | VARCHAR2(400) | Campo texto destinado ao retorno (informações separadas por ";") | OPERACIONAL | — |
| SEQUENCIA | NUMBER | Sequência da tabela - PrimaryKey | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Codigo da filial | OPERACIONAL | — |
| IDENTIFICARTRIB | VARCHAR2(200) | Indentificação do arquivo importado | OPERACIONAL | — |
| IDENTIFICARTRIBIPI | VARCHAR2(200) | Código de identificação do IPI | OPERACIONAL | — |
| IDENTIFICARTRIBPISCOFINS | VARCHAR2(200) | Código de identificação do PIS/COFINS | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
