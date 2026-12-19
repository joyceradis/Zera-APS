# Zera APS

Ferramenta independente de consulta rápida aos critérios e campos do e-SUS APS PEC. **Versão 0.9.1** (referência documental pública; não homologada como sistema assistencial).

[Abrir site](https://joyceradis.github.io/Zera-APS/) · [Modo consulta](https://joyceradis.github.io/Zera-APS/consulta.html) · [Roadmap](docs/ROADMAP.md) · [Issues](https://github.com/joyceradis/Zera-APS/issues) · [CI](https://github.com/joyceradis/Zera-APS/actions)

## Escopo
C3/C4/C5/C7, 25 regras, seleção de condições, busca global, tabela compacta, detalhes com fontes e conferência manual efêmera por critério. Sem C1/C2/C6, autenticação, cobrança, prontuário, integração PEC, acesso ao histórico ou cálculo de pontuação. A seleção não estabelece elegibilidade. Não inserir instruções administrativas em prontuário. O tema é a única preferência persistida no navegador.

Para consultar resultados municipais, metas da PAS e contratos, acesse o [painel de gestão do AuditorES](https://joyceradis.github.io/AuditorES/). As referências de financiamento ficam em [Financiamento federal](https://joyceradis.github.io/AuditorES/#financiamento-federal).

## Prioridades 2027
A [matriz de planejamento APS 2027](docs/PLANEJAMENTO-APS-2027.md) alinha o roadmap à Portaria GM/MS 10.994/2026 e aos pesos oficiais da NT 8/2026, sem modificar recomendações clínicas ou gerar apuração. A cobertura documental atual corresponde a 6/10 do peso nominal da qualidade eSF/eAP, não ao desempenho. C2 (desenvolvimento infantil, peso 2) é a primeira lacuna a especificar após os gates P0; C1 e C6 vêm depois. A [base de planejamento](data/planejamento-aps-2027.json) é separada da base clínica e não é carregada pelo modo consulta.

## Governança e contribuição
- [Roadmap e gates](docs/ROADMAP.md) · [Prioridades APS 2027](docs/PLANEJAMENTO-APS-2027.md) · [Decisões públicas](docs/DECISOES.md)
- [Governança, fronteiras e automação](docs/GOVERNANCA.md) · [Contribuição](CONTRIBUTING.md) · [Segurança](SECURITY.md)
- [Issues](https://github.com/joyceradis/Zera-APS/issues) · [Central de triagem técnica](https://github.com/joyceradis/Zera-APS/issues/17) · [Ações e evidências de CI](https://github.com/joyceradis/Zera-APS/actions)

O repositório é público. Não publicar dados de pacientes, segredos, material proprietário não divulgado ou planos reservados. A base clínica v0.3.0 tem revisão documental, não homologação. Os testes verificam software, não eficácia clínica.

## Estrutura
| Arquivo | Função |
|---|---|
| index.html / landing.css | Página comercial |
| consulta.html / consulta.css / app.js | Ambiente de consulta |
| theme.css / theme.js | Temas compartilhados |
| novidades-5-6.html | Referência complementar |
| [data/regras-aps-2026.json](data/regras-aps-2026.json) | Base editável de critérios do PEC, com códigos, janelas e referências por regra |
| [tools/gerar-base.py](tools/gerar-base.py) | Gera [data/regras.js](data/regras.js) a partir da base editável |
| [data/planejamento-aps-2027.json](data/planejamento-aps-2027.json) | Pesos e cobertura documental; planejamento apenas |
| [data/fontes-monitoradas.json](data/fontes-monitoradas.json) | Referências oficiais para vigilância, separadas da consulta |
| tests/ | Validação automatizada, estritamente sintética |
| docs/ | Roadmap, revisão documental, especificação e referências |
| AGENTS.md | Regras para colaboradores e agentes |

Os CSS legados sem dependência nas três páginas atuais foram removidos; permanecem disponíveis no histórico do Git. A branch do piloto autenticado não integra a versão pública.

Para revisar um critério, consulte a [revisão das fontes](docs/REVISAO-FONTES-2026-11-02.md) e as [referências de qualidade](docs/REFERENCIAS-E-QUALIDADE.md). O [roteiro de verificação](tests/QA.md) cobre a consulta no navegador.

## Desenvolvimento local
```sh
python -m http.server 8000
# Em outro terminal:
python tests/test_integrity.py
python tests/test_normative_watch.py
python tests/test_governance.py
node --check app.js && node --check theme.js && node --check data/regras.js
pip install playwright==1.56.0
python -m playwright install chromium
python tests/test_ui.py
```

Atualizar a base gerada apenas a partir do JSON com `python tools/gerar-base.py`. Usar dados sintéticos. A base normativa requer revisão vigente e validação local antes de adoção assistencial. Ver [QA](tests/QA.md), [referências](docs/REFERENCIAS-E-QUALIDADE.md) e [changelog](CHANGELOG.md). 
