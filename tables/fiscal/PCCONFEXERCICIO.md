# 📊 Tabela: PCCONFEXERCICIO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODGRUPOFILIAL | NUMBER(5,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| ANO | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPLANOCONTA | NUMBER(5,0) | Sem descrição | OPERACIONAL | — |
| CODCENTROCUSTO | NUMBER(5,0) | Sem descrição | OPERACIONAL | — |
| UTILIZA_CENTROCUSTO | CHAR(1) | Sem descrição | OPERACIONAL | — |
| CODCONTADOR | NUMBER(5,0) | Sem descrição | OPERACIONAL | — |
| CODSOCIO | NUMBER(5,0) | Sem descrição | OPERACIONAL | — |
| FORMAEXIBIRSALDO | VARCHAR2(1) | Indica a forma exibição saldos. | OPERACIONAL | — |
| TEXTOCONSFISCAL | CLOB | Indica texto conselho fiscal. | OPERACIONAL | — |
| TEXTOBALANCO | CLOB | Indica texto do balanço. | OPERACIONAL | — |
| SEQLANCPORFILIAL | VARCHAR2(1) | Sequência de lançamentos por filial | OPERACIONAL | — |
| TEXTOINFORMACOESSPED | CLOB | Texto para outras informações do SPED | OPERACIONAL | — |
| TEXTOINFREGJ801SPED | CLOB | Texto com informaçoes do Reg. J801 do SPED | OPERACIONAL | — |
| RESPTERMVERFINSSUBECD | NUMBER(5,0) | Responsável pelo termo de verificação para fins de substituição da ECD | OPERACIONAL | — |
| RESPLANCCONTAFINSSUBECD | NUMBER(5,0) | Responsável pela alteração de lançamentos contábeis para fins de substituição da ECD | OPERACIONAL | — |
| FORMATRIBLUCRO | VARCHAR2(1) | Forma de Tributação do Lucro para o LALUR/LACS: 1=Lucro Real, 2=Lucro Real/Abitrado, 3=Lucro Presumido/Real, 4=Lucro Presumido/Real/Arbitrado, 5=Lucro Presumido, 6=Lucro Arbitrado, 7=Lucro Presumido/Arbitrado, 8=Imune do IRPJ, 9=Isenta do IRPJ | OPERACIONAL | — |
| FORMAESTIMATIVAMES1 | VARCHAR2(1) | Forma de Determinação das Estimativas para o mês 1 do LALUR/LACS: R=Receita Bruta e Acréscimos, B=Balanço/Balancete de Suspensão/Redução | OPERACIONAL | — |
| FORMAESTIMATIVAMES2 | VARCHAR2(1) | Forma de Determinação das Estimativas para o mês 2 do LALUR/LACS: R=Receita Bruta e Acréscimos, B=Balanço/Balancete de Suspensão/Redução | OPERACIONAL | — |
| FORMAESTIMATIVAMES3 | VARCHAR2(1) | Forma de Determinação das Estimativas para o mês 3 do LALUR/LACS: R=Receita Bruta e Acréscimos, B=Balanço/Balancete de Suspensão/Redução | OPERACIONAL | — |
| FORMAESTIMATIVAMES4 | VARCHAR2(1) | Forma de Determinação das Estimativas para o mês 4 do LALUR/LACS: R=Receita Bruta e Acréscimos, B=Balanço/Balancete de Suspensão/Redução | OPERACIONAL | — |
| FORMAESTIMATIVAMES5 | VARCHAR2(1) | Forma de Determinação das Estimativas para o mês 5 do LALUR/LACS: R=Receita Bruta e Acréscimos, B=Balanço/Balancete de Suspensão/Redução | OPERACIONAL | — |
| FORMAESTIMATIVAMES6 | VARCHAR2(1) | Forma de Determinação das Estimativas para o mês 6 do LALUR/LACS: R=Receita Bruta e Acréscimos, B=Balanço/Balancete de Suspensão/Redução | OPERACIONAL | — |
| FORMAESTIMATIVAMES7 | VARCHAR2(1) | Forma de Determinação das Estimativas para o mês 7 do LALUR/LACS: R=Receita Bruta e Acréscimos, B=Balanço/Balancete de Suspensão/Redução | OPERACIONAL | — |
| FORMAESTIMATIVAMES8 | VARCHAR2(1) | Forma de Determinação das Estimativas para o mês 8 do LALUR/LACS: R=Receita Bruta e Acréscimos, B=Balanço/Balancete de Suspensão/Redução | OPERACIONAL | — |
| FORMAESTIMATIVAMES9 | VARCHAR2(1) | Forma de Determinação das Estimativas para o mês 9 do LALUR/LACS: R=Receita Bruta e Acréscimos, B=Balanço/Balancete de Suspensão/Redução | OPERACIONAL | — |
| FORMAESTIMATIVAMES10 | VARCHAR2(1) | Forma de Determinação das Estimativas para o mês 10 do LALUR/LACS: R=Receita Bruta e Acréscimos, B=Balanço/Balancete de Suspensão/Redução | OPERACIONAL | — |
| FORMAESTIMATIVAMES11 | VARCHAR2(1) | Forma de Determinação das Estimativas para o mês 11 do LALUR/LACS: R=Receita Bruta e Acréscimos, B=Balanço/Balancete de Suspensão/Redução | OPERACIONAL | — |
| FORMAESTIMATIVAMES12 | VARCHAR2(1) | Forma de Determinação das Estimativas para o mês 12 do LALUR/LACS: R=Receita Bruta e Acréscimos, B=Balanço/Balancete de Suspensão/Redução | OPERACIONAL | — |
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
| LALURLACSPORGRUPOEMP | VARCHAR2(1) | Escrituração por grupo de empresas (empresas com a mesma raiz de CNPJ) | OPERACIONAL | — |
| CODCONFEXERCICIO | NUMBER(8,0) | Código do Exercício | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
