<!--
GOS3 Maintainer / Engineering Agent
arquivo: README.md
responsabilidade: documentação canônica do repositório IBM System x3550 M2
agente: agent/llm
papel: Engineering Agent
fase: repository-hardening
data: 2026-12-10
hora: 16:00
antes: repositório sem documentação pública
depois: escopo, segurança, evidências e gates documentados
base: main
assinatura: GOS3 Maintainer / Engineering Agent · GOS3
commit: pending
@gos3-contract: 1
@version: 1.0.0
@resource: repository-readme
@checksum: sha256:pending-ci
@capability: documentation
-->

# IBM System x3550 M2 — Type 7946-PDY

Repositório público de engenharia para auditoria, documentação e manutenção controlada do IBM System x3550 M2 em Debian/Linux.

> **Regra de evidência:** sem prova, sem entrega. Nenhuma atualização de firmware deve ocorrer sem identificação exata do equipamento, pacote oficial aplicável, checksum, pré-condições e validação posterior.

## Escopo

- Inventário de hardware e firmware em modo somente leitura.
- Runbooks de preparação e manutenção com operações explicitamente identificadas.
- Procedência e integridade de pacotes de firmware.
- Diagnóstico de rede separado da auditoria de hardware.
- Integração CAD atribuída ao ParametrIX; este repositório mantém apenas o briefing e os critérios.

## Segurança do repositório público

Não publique senhas, tokens, credenciais IPMI, chaves SSH, certificados privados, endereços IP/MAC locais, números de série, UUIDs, inventários completos, logs BMC/SEL sem sanitização, relatórios brutos ou binários de firmware.

Use `.env` local, nunca versionado. O arquivo `.env.example` contém somente nomes/comentários e valores vazios. As regras de ignore não removem arquivos já rastreados; audite o histórico antes de publicar.

## Estrutura prevista

| Caminho | Finalidade |
|---|---|
| `hwprobe.sh` | Inventário de hardware e firmware, somente leitura |
| `hwprep.sh` | Preparação de manutenção com operações explícitas |
| `fwupdate.sh` | Validação e orquestração de firmware |
| `wan-failover.sh` | Experimento de failover de rede independente |
| `docs/` | Manuais oficiais e runbooks |
| `scripts/` | Verificadores de governança |
| `tests/` | Testes automatizados |
| `reports/` | Evidências locais; conteúdo ignorado pelo Git |
| `firmware/` | Pacotes locais; conteúdo ignorado pelo Git |

Os scripts operacionais locais ainda precisam ser revisados antes de serem adicionados ao repositório. Esta PR não os recria nem os substitui.

## Baseline reportado pelo operador

- Equipamento: IBM System x3550 M2, Type 7946-PDY.
- Baseboard FRU reportado: 49Y6512.
- BIOS: `-[D6E128AUS-1.03]-`, data 20/08/2009.
- IMM: firmware 1.05, IPMI 2.0.
- Sistema operacional: Debian 12.

Esses valores são evidência de uma coleta anterior, não substituem uma nova auditoria.

## Firmware

O catálogo oficial do equipamento é [Lenovo Support — System x3550 M2 Type 7946](https://datacentersupport.lenovo.com/br/pt/products/servers/system-x/system-x3550-m2/7946/downloads). A aplicabilidade de cada pacote deve ser confirmada no README/release notes do próprio pacote e nas instruções IBM. Não presuma que o firmware mais recente pode ser aplicado diretamente sobre qualquer versão instalada.

Consulte [docs/OFFICIAL_DOCUMENTATION.md](docs/OFFICIAL_DOCUMENTATION.md).

## Teste de memória e configuração

O registro fotográfico de 13/12/2026 documenta 48 GiB detectados e `Quick Memory Test Passed`. O teste completo e a validação individual por DIMM permanecem pendentes. Consulte [docs/MEMORY_AND_CONFIG_TEST_2026-12-13.md](docs/MEMORY_AND_CONFIG_TEST_2026-12-13.md) para resultados, sequência IBM de população e próximos passos.

## CAD no ParametrIX

A modelagem, vistas explodidas, detalhamento das peças e validação geométrica serão produzidos no ParametrIX. Este repositório não declara que imagens ou geometrias CAD já foram geradas. Consulte [docs/PARAMETRIX_CAD_BRIEF.md](docs/PARAMETRIX_CAD_BRIEF.md).

## Fluxo de manutenção

1. Coletar inventário somente leitura.
2. Confirmar modelo e versões instaladas.
3. Verificar origem, compatibilidade, versão e SHA-256 do pacote.
4. Conferir energia, temperatura, pré-requisitos e recuperação.
5. Atualizar um componente por vez, conforme sequência oficial.
6. Reinicializar e validar POST, BIOS/UEFI, IMM, RAID, discos e rede.
7. Publicar somente código e evidências sanitizadas.

Nenhuma atualização é autorizada por este README.
