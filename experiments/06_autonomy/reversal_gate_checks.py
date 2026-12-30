"""A54 controller symmetry, prefix invariance and independent integration."""
import numpy as np
import pandas as pd
from reversal_gate import Controller, RULES, SEEDS, trace, samples
from reversal_report import BASE,audit


def test_causal_mirror():
    rng = np.random.default_rng(5401)
    stream = [(0.,0.,0.),(.8,2.,0.),(-1.,0.,2.),(0.,0.,0.)]
    stream.extend((rng.uniform(-1,1),*rng.uniform(0,4,2)) for _ in range(140))
    for rule in RULES:
        def run(seq):
            gate = Controller(rule)
            return np.array([gate.update(*args) for args in seq])
        result = run(stream)
        np.testing.assert_array_equal(run(stream[:51]+stream[::-1])[:51],result[:51])
        np.testing.assert_allclose(run([(-x,r,l) for x,l,r in stream]),result*[1,1,-1])
        if rule=="motor":
            np.testing.assert_array_equal(run([(x,0.,0.) for x,l,r in stream]),result)


def test_archive():
    with np.load(BASE+"body.npz") as f:
        assert len(f.files)==32
        data = dict(f)
    for name,frame in zip(["summary","events","gates"],audit(data)):
        pd.testing.assert_frame_equal(frame,pd.read_csv(BASE+name+".csv"),check_dtype=False,
                                      check_exact=False,atol=1e-10,rtol=1e-10)
    for tag in ("a39","a42"):
        for seed in SEEDS:
            left,right = samples(tag,seed)
            for rule in RULES:
                d = trace(tag,seed,rule)
                y,last = 0.,0
                expected = [0.]
                for x,l,r in zip(d.target.iloc[1:],left,right):
                    tau = .02 if rule=="motor" and y*x<0 else .1
                    if rule=="sensory" and l+r>=1 and abs((l-r)/(l+r))>=.4:
                        if np.sign(l-r)!=last:
                            y = 0.
                        last = np.sign(l-r)
                    for _ in range(500):
                        y += (x-y)*.0001/tau
                    expected.append(y)
                np.testing.assert_allclose(data[f"{tag}_{seed}_{rule}"][:,1],expected,atol=1e-10,rtol=0)
