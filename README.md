# openevolve-blood: an OpenEvolve CLI alternative in Blood for evolutionary code search

openevolve-blood is an independent port of the [OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve) 0.4.1 command line tool written in [Blood](https://github.com/anomalyco/blood) for evolutionary code search. It starts from a program and a Python evaluation script that scores it, asks a model or custom command for edits, and keeps the best and most varied programs in islands using the same arguments, configuration files, prompts, log lines, checkpoints and exit codes as OpenEvolve 0.4.1. It is for developers running iterative code evolution who want lower tool overhead and memory use without installing the `openevolve` Python package, while still using `python3` for evaluator scripts. This port is not made or endorsed by the original project, and both Blood and this tool are pre-alpha.

Part of [Mac on Blood](https://github.com/Angroys/mac-on-blood), a collection of open source tools and Python libraries rebuilt in Blood.

## Build

With Blood 0.0.23, in this folder:

```sh
blood build . -o openevolve-blood --release
blood test .
```

Evaluation files are Python, as in the original, so `python3` must be installed. Set `OPENEVOLVE_PYTHON` to use
another interpreter. The `openevolve` package isn't needed.

## Use

```sh
./openevolve-blood example/program.py example/evaluator.py -c example/config.yaml -o out
./openevolve-blood example/program.py example/evaluator.py -c example/config.yaml -o out \
    --checkpoint out/checkpoints/checkpoint_40 -i 20
./openevolve-blood -h
```

The example needs no model. Its `llm.command` runs `example/mutate.py`, which moves one number at random:

```yaml
llm:
  primary_model: toy
  command: [python3, example/mutate.py]
```

Such a command gets `{"model", "system", "user", "seed"}` as JSON on standard input and prints its answer, a
SEARCH/REPLACE block or a whole program. This provider is an addition. The original's `openai` (and any server with
that API), `claude_code` and `copilot_cli` providers and its manual mode work too.

With `random_seed` set and `parallel_evaluations: 1`, a run with a repeatable command repeats itself. With more
workers the order in which results arrive can change it, as in the original.

## Missing

- The Python library: `run_evolution`, `evolve_function`, custom model clients, population strategies and island selectors
- Coevolution and the AlphaEvolve compatibility modules
- The `codex_app_server` provider and `hdf5` traces; both stop with a message
- The scripts next to the original command: the web visualizer and the manual-mode web page

## Not tested

Real model services. The providers were tested against local stand-ins, and Azure, Gemini and Mistral not at all.

## Different

- Evaluation files run in separate Python processes, through a short Python script kept in `runner.blood`. One that goes over its time limit is stopped; the original
  leaves it running.
- The traceback kept for a failed evaluation holds the evaluation file's frames, not the tool's own. The prompt that
  shows it is shorter.
- Random template variations are drawn from the seed and the iteration, so they differ from the original's.
- Messages for broken YAML give the line and column only.
- Usage text shows this command's name.

## Measured

Compared with OpenEvolve 0.4.1 on Python 3.15, an Apple silicon Mac, with a local stand-in for the model and two
workers. Medians of 3 runs, one run for 1000 iterations. The Mac was very busy, so times are approximate.

| | openevolve-blood | OpenEvolve |
|---|---|---|
| `--help` | under 0.01 s, 1.2 MB | 0.24 s, 31 MB |
| 10 iterations | 0.38 s, 88 MB | 0.46 s, 158 MB |
| 200 iterations | 0.50 s, 95 MB | 1.4 s, 172 MB |
| 1000 iterations, 8 KB program | 3.9 s, 180 MB | 22 s, 1402 MB |

Memory is the sampled peak of all processes together, Python ones included; for `--help` it is the peak of the one
process. The original ran with a small replacement for the `openai` package, so with the real one it needs more time
and memory than shown.

Time spent waiting for a real model or a slow evaluation is the same for both.

## Credit and licence

The design, prompts, messages and file formats come from OpenEvolve by its authors, under the Apache License 2.0.
This port is under the same licence; see [LICENSE](LICENSE). It was rewritten in Blood, with changes listed above.

## Questions

### Can openevolve-blood replace OpenEvolve 0.4.1?

Only for parts of the command line workflow, and both Blood and this tool are pre-alpha. It does not include the Python library (run_evolution, evolve_function, custom model clients, population strategies or island selectors), coevolution, AlphaEvolve compatibility modules, the codex_app_server provider, hdf5 traces, or the web visualizer and manual-mode web page. Real model services have not been tested; providers were tested only against local stand-ins, and Azure, Gemini and Mistral were not tested at all.

### How does openevolve-blood compare to OpenEvolve in speed and memory?

In measurements by this project on an Apple silicon Mac with a local stand-in model and two workers, 200 iterations took 0.50 s and 95 MB sampled peak memory versus 1.4 s and 172 MB for OpenEvolve 0.4.1. At 1000 iterations on an 8 KB program, openevolve-blood took 3.9 s and 180 MB versus 22 s and 1402 MB. Time spent waiting for a real model or a slow Python evaluation script is the same for both.

### Does openevolve-blood still need Python or the OpenEvolve package, and which providers work?

You do not need the openevolve Python package, but python3 must still be installed because evaluation files are Python (set OPENEVOLVE_PYTHON to pick another interpreter). It supports the openai provider and compatible servers, claude_code, copilot_cli, manual mode, and an added llm.command provider that pipes JSON to a local command. Unlike the original, an evaluation process that exceeds its time limit is stopped instead of left running.
