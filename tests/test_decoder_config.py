"""Guard the decoder fix: eval must not fall back to greedy decoding.

mlx_lm.generate defaults to make_sampler(temp=0.0) with no repetition penalty. With
those defaults a small overfit model loops ("I will send it to you later." x6), which
makes the model look far worse than it is and corrupts every eval number derived from
it. This asserts the configuration rather than running a generation, so it stays cheap.
"""
import sys
sys.path.insert(0, "scripts")
import eval as E

assert E.DECODE_TEMP > 0, "temp 0 is greedy decoding -- the loop bug"
assert E.DECODE_REP_PENALTY > 1.0, "repetition penalty must be > 1 to suppress loops"
assert E.DECODE_REP_CONTEXT >= 32, "repetition context too short to catch sentence loops"
assert isinstance(E.DECODE_SEED, int), "sampling must be seeded or runs are incomparable"

src = open("scripts/eval.py").read()
assert "sampler=make_sampler" in src, "generate() not given a sampler"
assert "repetition_penalty=DECODE_REP_PENALTY" in src, "penalty not wired into generate()"
assert "mx.random.seed" in src, "seed not set; eval runs would not be reproducible"

print(f"PASS: temp={E.DECODE_TEMP} top_p={E.DECODE_TOP_P} "
      f"rep_penalty={E.DECODE_REP_PENALTY} ctx={E.DECODE_REP_CONTEXT} seed={E.DECODE_SEED}")
