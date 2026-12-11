<!--
GOS3 Maintainer / Engineering Agent
arquivo: docs/PARAMETRIX_CAD_BRIEF.md
responsabilidade: requisitos CAD para modelagem do x3550 M2 no ParametrIX
agente: agent/llm
papel: Engineering Agent
fase: cad-handoff
data: 2026-12-10
hora: 16:00
antes: intenção visual sem critérios de aceitação
depois: briefing CAD com proveniência e gates de engenharia
base: main
assinatura: GOS3 Maintainer / Engineering Agent · GOS3
commit: pending
@gos3-contract: 1
@version: 1.0.0
@resource: parametrix-cad-brief
@checksum: sha256:pending-ci
@capability: specification-only
-->

# ParametrIX CAD brief — IBM System x3550 M2

## Limite de responsabilidade

ParametrIX é o ambiente designado para produzir e validar o CAD. Este documento é apenas um briefing: não afirma que geometria, vistas explodidas ou desenhos de fabricação já existam.

## Entregáveis esperados no ParametrIX

1. Montagem geral do chassi IBM System x3550 M2 Type 7946.
2. Corpos separados e identificados para componentes cuja geometria tenha fonte verificável.
3. Vistas frontal, traseira, laterais, superior e isométrica.
4. Vista explodida baseada na árvore real da montagem e BOM com identificadores estáveis.
5. Vistas individuais de tampa, módulos de ventilação, fontes, carriers de disco, risers e dutos/baffles, conforme referências disponíveis.
6. Exportação STEP e prévias STL/3MF somente após validação geométrica.
7. Proveniência de cada dimensão: manual oficial, medição física ou estimativa explicitamente marcada.

## Direção visual

Conceito industrial premium, mantendo a identidade e a função do equipamento:

- Chassi: grafite fosco `#20252B`.
- Metal estrutural: alumínio escovado `#AEB6BE`.
- Detalhes removíveis selecionados: anodizado champagne discreto `#B89A68`.
- Identificação: cinza claro `#E8ECEF`.
- Fixadores e interfaces funcionais: acabamento metálico neutro.

A paleta é referência visual, não especificação de processo ou afirmação sobre o acabamento original IBM. A referência “US$ 20k” significa padrão de apresentação premium, não avaliação ou preço do servidor.

## Restrições e aceitação

- Preservar envelope 1U, interfaces de painel/trilhos e geometria dos bays.
- Não inventar dimensões: valores desconhecidos ficam marcados `UNVERIFIED`.
- Preservar fluxo de ar, aberturas, direção dos ventiladores, acessos de serviço e etiquetas.
- Distinguir peças IBM originais de acabamentos conceituais.
- Vista explodida sem componentes duplicados ou flutuantes.
- Validar unidades, bounding box, interseções, restrições e round-trip de exportação.
- Não liberar fabricação sem dimensões críticas rastreáveis e revisão humana.
