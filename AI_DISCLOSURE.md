# AI Disclosure

This library was developed with AI assistance (Claude, Anthropic) at the structural and implementation level. The core analytical concepts originated with the author.

**What the author contributed:** The signal analysis logic — entropy calculation, symbol frequency analysis, LCS-based sync word search, common prefix detection — was written by the author and ported from prior exploratory research code. The author also wrote `bitstream.py`, `bitkit_io.py`, `__init__.py`, and the majority of `tests.py`.

**What AI contributed:** Claude proposed the library structure and module breakdown, and wrote `viz.py` (matplotlib boilerplate) and `segment.py` (the `ProtocolStructure` class and `infer_structure` function) in full. Claude also wrote one analysis function (`find_lcs_sequence`), several test cases, and reviewed all author-written code for bugs throughout development.

**In summary:** The intellectual substance of the analysis is the author's own work. AI assistance was used to scaffold the library structure, fill in boilerplate, and provide code review.
