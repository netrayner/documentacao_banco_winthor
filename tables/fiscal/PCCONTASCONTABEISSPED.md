# 📊 Tabela: PCCONTASCONTABEISSPED

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| COD_CTA_REF | VARCHAR2(60) | Código da conta correlacionada no Plano de Contas Referenciado, publicado pela RFB | OPERACIONAL | — |
| CNPJ_EST | VARCHAR2(14) | CNPJ do estabelecimento, no caso da conta informada no campo COD_CTA ser específica de um estabelecimento | OPERACIONAL | — |
| GERARSPED | VARCHAR2(1) | Sim ou Não (S ou N), para saber se deve ou não gerar o registro no SPED(padrão S) | OPERACIONAL | — |
| SEQCONTCONTSPED | NUMBER | Número de sequência da tabela | CHAVE PRIMÁRIA (PK) | — |
| TIPOCONTA | VARCHAR2(1) | Tipo de Conta = Normal (N) ou Resultado (R ) | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial da conta - Quando informado 99 é porque essa conta será utiliazada para todas as filiais | OPERACIONAL | — |
| REGISTROSPED | VARCHAR2(4) | Registro do SPED que será gerado | OPERACIONAL | — |
| CODFISCAL | NUMBER(8,0) | Código Fiscal a ser utiliazado no serviço e na geração do SPED | OPERACIONAL | — |
| CSTPISCOFINS | NUMBER(3,0) | Código de Situação Tributária do PIS/COFINS | OPERACIONAL | — |
| NATUREZAFISCAL | VARCHAR2(4) | Natureza Fiscal ("NSE" Entrada de Nota de Serviço (Espécie NS), "NSS" Saída de Nota de Serviço (Espécie NS), "NFEM" Entrada de Mercadoria - (Espécie NF), "NFSM" Saída de Mercadoria - (Espécie NF), "CTES" Entrada de Serviços Transportes - (Espécie CT) e "CTSS" Saída de Serviços Transportes - (Espécie CT) ) | OPERACIONAL | — |
| DT_ALT | DATE | Data da inclusão/alteração | OPERACIONAL | — |
| COD_NAT_CC | VARCHAR2(2) | Código da natureza da conta/grupo de contas: 01 - Contas de ativo 02 - Contas de passivo; 03 - Patrimônio líquido; 04 - Contas de resultado; 05 - Contas de compensação; 09 - Outras | OPERACIONAL | — |
| IND_CTA | VARCHAR2(1) | Indicador do tipo de conta:    S - Sintética (grupo de contas);    A - Analítica (conta) | OPERACIONAL | — |
| NIVEL | VARCHAR2(5) | Nível da conta analítica/grupo de contas | OPERACIONAL | — |
| COD_CTA | VARCHAR2(255) | Código da conta analítica/grupo de contas | OPERACIONAL | — |
| NOME_CTA | VARCHAR2(60) | Nome da conta analítica/grupo de contas | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
