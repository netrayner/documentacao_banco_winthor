# 📊 Tabela: PCCONFSPEDECF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ANO | NUMBER(4,0) | Ano referência da configuração | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Cód. da filial referência da configuração | CHAVE PRIMÁRIA (PK) | — |
| CODGRUPOFILIAL | NUMBER(5,0) | Cód. do grupo da filial referência da configuração | CHAVE PRIMÁRIA (PK) | — |
| FORMATRIBLUCRO | VARCHAR2(1) | Forma de Tributação do Lucro para o LALUR/LACS: 1=Lucro Real, 2=Lucro Real/Abitrado, 3=Lucro Presumido/Real, 4=Lucro Presumido/Real/Arbitrado, 5=Lucro Presumido, 6=Lucro Arbitrado, 7=Lucro Presumido/Arbitrado, 8=Imune do IRPJ, 9=Isenta do IRPJ | OPERACIONAL | — |
| FORMAESTIMATIVAMES1 | VARCHAR2(1) | Forma de Determinação das Estimativas para o mês 1 do LALUR/LACS: 0=Fora do período de apuração, E=Receita Bruta e Acréscimos, B=Balanço/Balancete de Suspensão/Redução | OPERACIONAL | — |
| FORMAESTIMATIVAMES2 | VARCHAR2(1) | Forma de Determinação das Estimativas para o mês 2 do LALUR/LACS: 0=Fora do período de apuração, E=Receita Bruta e Acréscimos, B=Balanço/Balancete de Suspensão/Redução | OPERACIONAL | — |
| FORMAESTIMATIVAMES3 | VARCHAR2(1) | Forma de Determinação das Estimativas para o mês 3 do LALUR/LACS: 0=Fora do período de apuração, E=Receita Bruta e Acréscimos, B=Balanço/Balancete de Suspensão/Redução | OPERACIONAL | — |
| FORMAESTIMATIVAMES4 | VARCHAR2(1) | Forma de Determinação das Estimativas para o mês 4 do LALUR/LACS: 0=Fora do período de apuração, E=Receita Bruta e Acréscimos, B=Balanço/Balancete de Suspensão/Redução | OPERACIONAL | — |
| FORMAESTIMATIVAMES5 | VARCHAR2(1) | Forma de Determinação das Estimativas para o mês 5 do LALUR/LACS: 0=Fora do período de apuração, E=Receita Bruta e Acréscimos, B=Balanço/Balancete de Suspensão/Redução | OPERACIONAL | — |
| FORMAESTIMATIVAMES6 | VARCHAR2(1) | Forma de Determinação das Estimativas para o mês 6 do LALUR/LACS: 0=Fora do período de apuração, E=Receita Bruta e Acréscimos, B=Balanço/Balancete de Suspensão/Redução | OPERACIONAL | — |
| FORMAESTIMATIVAMES7 | VARCHAR2(1) | Forma de Determinação das Estimativas para o mês 7 do LALUR/LACS: 0=Fora do período de apuração, E=Receita Bruta e Acréscimos, B=Balanço/Balancete de Suspensão/Redução | OPERACIONAL | — |
| FORMAESTIMATIVAMES8 | VARCHAR2(1) | Forma de Determinação das Estimativas para o mês 8 do LALUR/LACS: 0=Fora do período de apuração, E=Receita Bruta e Acréscimos, B=Balanço/Balancete de Suspensão/Redução | OPERACIONAL | — |
| FORMAESTIMATIVAMES9 | VARCHAR2(1) | Forma de Determinação das Estimativas para o mês 9 do LALUR/LACS: 0=Fora do período de apuração, E=Receita Bruta e Acréscimos, B=Balanço/Balancete de Suspensão/Redução | OPERACIONAL | — |
| FORMAESTIMATIVAMES10 | VARCHAR2(1) | Forma de Determinação das Estimativas para o mês 10 do LALUR/LACS: 0=Fora do período de apuração, E=Receita Bruta e Acréscimos, B=Balanço/Balancete de Suspensão/Redução | OPERACIONAL | — |
| FORMAESTIMATIVAMES11 | VARCHAR2(1) | Forma de Determinação das Estimativas para o mês 11 do LALUR/LACS: 0=Fora do período de apuração, E=Receita Bruta e Acréscimos, B=Balanço/Balancete de Suspensão/Redução | OPERACIONAL | — |
| FORMAESTIMATIVAMES12 | VARCHAR2(1) | Forma de Determinação das Estimativas para o mês 12 do LALUR/LACS: 0=Fora do período de apuração, E=Receita Bruta e Acréscimos, B=Balanço/Balancete de Suspensão/Redução | OPERACIONAL | — |
| ENTIDADEIMUNEISENTA | NUMBER(8,0) | Tipo de entidade Imune ou Isenta para o LALUR/LACS: veja tabela PCENTIDADEIMUNEISENTA | OPERACIONAL | — |
| PERIODOAPURIRPJCSLL | VARCHAR2(1) | Período de Apuração do IRPJ e CSLL para o LALUR/LACS: A=Anual, T=Trimestral | OPERACIONAL | — |
| FORMATRIBPERIODO1TRIM | VARCHAR2(1) | Forma de Tributação do 1. Trimestre para o LALUR/LACS: R=REAL, P=Presumido, A=Arbitrado, E=Real Estimativa | OPERACIONAL | — |
| FORMATRIBPERIODO2TRIM | VARCHAR2(1) | Forma de Tributação do 2. Trimestre para o LALUR/LACS: R=REAL, P=Presumido, A=Arbitrado, E=Real Estimativa | OPERACIONAL | — |
| FORMATRIBPERIODO3TRIM | VARCHAR2(1) | Forma de Tributação do 3. Trimestre para o LALUR/LACS: R=REAL, P=Presumido, A=Arbitrado, E=Real Estimativa | OPERACIONAL | — |
| FORMATRIBPERIODO4TRIM | VARCHAR2(1) | Forma de Tributação do 4. Trimestre para o LALUR/LACS: R=REAL, P=Presumido, A=Arbitrado, E=Real Estimativa | OPERACIONAL | — |
| TIPOESCRITURACAO | VARCHAR2(1) | Tipo da Escrituração para o LALUR/LACS: C=Obrigadas a entregar a ECD..., L=Livro Caixa... | OPERACIONAL | — |
| ATIVTRIBPELOIRPJ | VARCHAR2(1) | Existência de Atividades Tributadas pelo IRPJ para Imunes e Isentas para o LALUR/LACS: A=Anual, D=Desobrigada, T=Trimestral | OPERACIONAL | — |
| OPTANTEPELOREFINS | VARCHAR2(1) | Optante pelo REFINS para o LALUR/LACS: S=Sim, N=Não | OPERACIONAL | — |
| OPTANTEPELOPAES | VARCHAR2(1) | Optante pelo PAES para o LALUR/LACS: S=Sim, N=Não | OPERACIONAL | — |
| APURACAOCSLL | VARCHAR2(1) | Apuração do CSLL para o LALUR/LACS: A=Anual, D=Desobrigada, T=Trimestral | OPERACIONAL | — |
| OPTANTELEI12973DE2014 | VARCHAR2(1) | Optante pela aplicacao das disposicoes da Lei n. 12.973/2014 para o ano-calendario de 2014 para o LALUR/LACS: S=Sim, N=Não | OPERACIONAL | — |
| TEMDIFCONTABSOCIETARIAFCONT | VARCHAR2(1) | Tem diferencas entre a contabilidade societaria e Fcont para o LALUR/LACS: S=Sim, N=Não | OPERACIONAL | — |
| ALIQUOTACSLLPARAPJ | VARCHAR2(2) | PJ sujeita a Aliquota da CSLL de 9% ou 17% ou 20% para o LALUR/LACS: 9=9%, 17=17%, 20=20% | OPERACIONAL | — |
| QUALIFICACAOPJ | VARCHAR2(1) | Qualificação da pessoa jurídica para o LALUR/LACS: 1=PJ em Geral, 2=PJ componente do sist. financ., 3=Sociedades seguradoras... | OPERACIONAL | — |
| LALURLACSBLOQUEADOS | VARCHAR2(1) | Os livros estão com todos os períodos bloqueados para edição e inclusão: S=Sim, N=Não | OPERACIONAL | — |
| LALURBLOQUEADOPERIODO1 | CHAR(1) | Os livros estão bloqueados para edição e inclusão no período 1: S=Sim, N=Não | OPERACIONAL | — |
| LALURBLOQUEADOPERIODO2 | CHAR(1) | Os livros estão bloqueados para edição e inclusão no período 2: S=Sim, N=Não | OPERACIONAL | — |
| LALURBLOQUEADOPERIODO3 | CHAR(1) | Os livros estão bloqueados para edição e inclusão no período 3: S=Sim, N=Não | OPERACIONAL | — |
| LALURBLOQUEADOPERIODO4 | CHAR(1) | Os livros estão bloqueados para edição e inclusão no período 4: S=Sim, N=Não | OPERACIONAL | — |
| LALURBLOQUEADOPERIODO5 | CHAR(1) | Os livros estão bloqueados para edição e inclusão no período 5: S=Sim, N=Não | OPERACIONAL | — |
| LALURBLOQUEADOPERIODO6 | CHAR(1) | Os livros estão bloqueados para edição e inclusão no período 6: S=Sim, N=Não | OPERACIONAL | — |
| LALURBLOQUEADOPERIODO7 | CHAR(1) | Os livros estão bloqueados para edição e inclusão no período 7: S=Sim, N=Não | OPERACIONAL | — |
| LALURBLOQUEADOPERIODO8 | CHAR(1) | Os livros estão bloqueados para edição e inclusão no período 8: S=Sim, N=Não | OPERACIONAL | — |
| LALURBLOQUEADOPERIODO9 | CHAR(1) | Os livros estão bloqueados para edição e inclusão no período 9: S=Sim, N=Não | OPERACIONAL | — |
| LALURBLOQUEADOPERIODO10 | CHAR(1) | Os livros estão bloqueados para edição e inclusão no período 10: S=Sim, N=Não | OPERACIONAL | — |
| LALURBLOQUEADOPERIODO11 | CHAR(1) | Os livros estão bloqueados para edição e inclusão no período 11: S=Sim, N=Não | OPERACIONAL | — |
| LALURBLOQUEADOPERIODO12 | CHAR(1) | Os livros estão bloqueados para edição e inclusão no período 12: S=Sim, N=Não | OPERACIONAL | — |
| APURACAOBLOQUEADA | VARCHAR2(1) | Os registros da apuração estão bloqueados para edição e inclusão: S=Sim, N=Não | OPERACIONAL | — |
| LUCRODAEXPLORACAO | VARCHAR2(1) | A empresa possui benefícios fiscais calculados com base no lucro da exploração: S=Sim, N=Não | OPERACIONAL | — |
| IDENTIFRECONHECIMENTORECEITA | VARCHAR2(1) | Identificação de reconhecimento de Receita: 1=Regime de caixa / 2=Regime de competência | OPERACIONAL | — |
| IND_PART_EXT | VARCHAR2(1) | Participação no exterior (registro 0020) | OPERACIONAL | — |
| IDENTIFICACAODEREX | VARCHAR2(1) | Identificação DEREX | OPERACIONAL | — |
| IND_SIT_INI_PER | NUMBER(8,0) | Identificação do início do período | OPERACIONAL | — |
| IND_ATIV_RURAL | VARCHAR2(1) | Identificação de atividade rural | OPERACIONAL | — |
| IND_COM_EXP | VARCHAR2(1) | Identificação de PJ Comercial Exportadora | OPERACIONAL | — |
| IND_ROY_PAG | VARCHAR2(1) | Identificação de Royalties Pagos a Beneficiários do Brasil e do Exterior | OPERACIONAL | — |
| IND_PGTO_REM | VARCHAR2(1) | Identificação de Pagamentos ou Remessas a Título de Serviços, Juros e Dividendos a Beneficiários do Brasil e do Exterior | OPERACIONAL | — |
| PRECO_TRANSFERENCIA | VARCHAR2(1) | Opção pelas novas regras de preços de transferência no ano calendário 2023 | OPERACIONAL | — |
| POSSUI_CEBRAS | VARCHAR2(1) | Possui Certificado de Entidade Beneficente de Assistência Social (CEBRAS) | OPERACIONAL | — |
| CEBAS | VARCHAR2(255) | Número CEBAS que a entidade possui. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
