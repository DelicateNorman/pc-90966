# PC-90966 — Single crossings and two-frequency recovery for fundamental Love waves

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions.

[Proof](submission/proof.pdf) · [Source](submission/proof.md) · [Work log](log.md) · [Selected timestamped actions](trace/actions.jsonl)

We give an exact intersection criterion on two ordered families, allowing changes in all four parameters in the first. The result also classifies which two unknown coordinates can always be recovered from two distinct fundamental phase speeds with the remaining coordinates fixed. Here $a,b$ are the moduli and $h,l$ the thicknesses.

| Unknown parameters | Result |
|---|---|
| $(h,l),(a,l),(b,l),(a,h)$ | Every pair of distinct positive frequencies identifies the parameters. The inverse is Lipschitz on compact subsets. |
| $(a,b)$ | [At least two coincidences](submission/two.json) |
| $(b,h)$ | [At least four coincidences](submission/four.json) |
| $(a,b,h)$ | [At least five coincidences](submission/five.json) |

The general six-frequency problem remains open.

## Verification

For the certified examples, use Python 3 with python-flint. For an additional sensitivity diagnostic, use mpmath with assertions enabled.

~~~sh
python3 -B submission/examples.py
python3 -B submission/ratios.py
~~~

[Impedance sign certificates](examples.txt) · [Sensitivity checks](ratios.txt). The first script uses 300-bit real balls for strict signs and checks altered inputs. The second computes parameter derivatives of transfer matrices at 70 decimal digits. The proof of monotonicity is analytic.

An independent verification uses [the rational transfer checker from the proposal](https://github.com/DelicateNorman/love-curves/blob/00ace72d9750ac74090a41844a398927298ae1d7/check.py). With that file in the current directory, run each command separately.

~~~sh
python3 -B check.py submission/two.json
python3 -B check.py submission/four.json
python3 -B check.py submission/five.json
~~~

[Transfer results](transfer.txt). Each command prints the lower count and then **BELOW SIX** with exit status 1. This is the expected result for these partial claims. The supplied certificates make no claim that a further crossing is impossible.

To typeset the proof with Pandoc and pdfLaTeX, run

~~~sh
pandoc submission/proof.md --number-sections -s -V geometry:margin=0.8in -V fontsize=11pt -V fontfamily=amsfonts -V colorlinks=true -o proof.pdf
~~~

Tools included OpenAI Codex (gpt-6.3-astra high), Python, NumPy, SciPy, mpmath, SymPy, python-flint, GNU C++, Pandoc, pdfLaTeX, Poppler, GitHub tools and web search.
