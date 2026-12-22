# 📊 Tabela: PCMUNICIPIOSZFALC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODREGRA | NUMBER(10,0) | Sequencial ID da Regra para identificação mais eficaz. | CHAVE PRIMÁRIA (PK) | — |
| TIPOZONA | VARCHAR2(6) | Tipo da Zona identificado na NT | OPERACIONAL | — |
| CODMUNICIPIOORIGEM | NUMBER(7,0) | Código do município (IBGE) de origem | OPERACIONAL | — |
| CODMUNICIPIODESTINO | NUMBER(7,0) | Código do município (IBGE) de destino | OPERACIONAL | — |
| ORIGEMREGISTRO | VARCHAR2(1) | M=carga oficial via migration; C=cadastro do cliente | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | Define status do cadastro | OPERACIONAL | — |
| PERSONALIZADO | VARCHAR2(1) | S=personalizado pelo cliente; N=carga oficial da migration | OPERACIONAL | — |
| DTATUALIZACAO | DATE | Data de atualização do registro | OPERACIONAL | — |
| UFORIGEM | VARCHAR2(2) | UF de Origem | OPERACIONAL | — |
| UFDESTINO | VARCHAR2(2) | UF de Destino | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
