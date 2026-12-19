# Contribuição técnica

Leia [AGENTS.md](AGENTS.md), [governança](docs/GOVERNANCA.md), [roadmap](docs/ROADMAP.md) e [QA](tests/QA.md). O produto é uma referência documental. Dados e ideias não públicos não devem ser enviados a este repositório.

1. Verifique se existe issue no [roadmap](docs/ROADMAP.md); para triagem pública, use [#17](https://github.com/joyceradis/Zera-APS/issues/17), evitando duplicatas. Dúvida de segurança deve seguir [SECURITY.md](SECURITY.md).
2. Registre escopo, hipótese, evidência esperada, critérios de saída, risco e dependências. Não avance gates P0 por conveniência nem escreva nova regra sem fonte oficial.
3. Crie branch da main e mantenha mudanças pequenas. Não reutilize branches históricas como base; não toque em AuditorES. Confira diff e licenças.
4. Revise fontes por regra quando houver impacto clínico (seção, data, versão, profissionais, temporalidade e exceções), gere o JS pelo script indicado e teste dados sintéticos.
5. Rode os comandos abaixo. Registre resultados reais, ambiente, falhas, cliques e limitações no PR; não invente métricas ou validações.
6. Aguarde revisão e checks no PR. Nenhuma aprovação de código equivale a avaliação clínica ou homologação local. Se houver falha, bloqueie promoção, corrija ou proponha reversão.

```sh
python tests/test_integrity.py
python tests/test_normative_watch.py
python tests/test_governance.py
node --check app.js
node --check theme.js
node --check data/regras.js
# Ambiente de interface: Playwright 1.56.0 + Chromium, conforme tests/QA.md
python tests/test_ui.py
```

Política de automação: sem serviços pagos/novos, chaves, acessos a sistemas de saúde, mudança de licença/visibilidade/hosting ou merge automático. Trabalhos de escopo proprietário são conduzidos somente em ambiente separado e privado, não em branches públicas.
