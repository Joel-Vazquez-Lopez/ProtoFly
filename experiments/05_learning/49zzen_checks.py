"""Public replay tests for DPM inhibition and the projection into PAM afferents."""
from importlib import import_module

import numpy as np
import pandas as pd

checks = import_module("49zzdw_checks")
read,replay,compare = checks.read,checks.replay,checks.compare


def test_apl_continuum():
    en = import_module("49zzen_apl")
    d,b,s = en.summarize(*en.thresholds())
    compare("en-trials en-bounds en-summary",[d,b,s])
    assert not b.possible.any() and (s.full_total==64).all()


def test_input_replacement():
    d,b,s = import_module("49zzeo_contrast").audit()
    compare("eo-effects eo-bounds eo-summary",[d,b,s])
    assert not b.feasible.any() and not d[d.part!="total"].direction.any()


def test_direct_timing():
    s,q,h = import_module("49zzep_arrivals").audit(**replay("ep-replay"))
    compare("ep-summary ep-screen",[s,q])
    assert h.empty and q.passed.sum()==19 and q[q.passed].control.all()


def test_direct_population():
    d,s = import_module("49zzeq_population").audit()
    compare("eq-scores eq-summary",[d,s])
    assert s[s.passed].group.tolist()==["CB0573"]


def test_distance_groups():
    d = import_module("49zzer_distance").audit(read("er-groups"),**replay("er-replay"))
    compare("er-summary",[d])
    assert (d.passed==(d.hop>1)).all()


def test_matched_population():
    d,t = import_module("49zzes_matched").audit(**replay("es-replay"))
    compare("es-summary es-draws",[d,t])
    assert t.passed.sum()==223 and t.worst.median()==8
    paths = read("es-paths")
    assert len(paths)==340 and paths[paths.active&paths.aligned].relay_cell.unique().tolist()==["SAD084"]


def test_pooled_drive():
    s = import_module("49zzet_projection").audit(**replay("et-replay"))
    compare("et-summary",[s])
    assert len(s)==21 and not s.passed.any()


def test_weight_controls():
    s,t = import_module("49zzeu_weight").audit(read("eu-edges"),read("eu-nodes"))
    compare("eu-summary eu-leaders",[s,t])
    assert set(s[s.passed].stage)=={"benchmark","connected","copies"}


def test_dilution():
    d,g,s = import_module("49zzev_dilution").audit()
    compare("ev-targets ev-groups ev-summary",[d,g,s])
    assert not g.canceled.any() and set(s[s.passed].stage)=={"weighted_responsive","pooled_responsive"}


def test_region_projection():
    s = import_module("49zzew_regions").audit(read("ew-edges"))
    compare("ew-summary",[s])
    assert len(s)==69 and s[s.passed].region.tolist()==["GNG"]


def test_gng_recipient_controls():
    s,d,r = import_module("49zzex_gng").audit(read("ex-edges"),**replay("ex-replay"))
    compare("ex-summary ex-inputs ex-leaders",[s,d,r])
    assert set(s[s.passed].stage)=={"GNG"} and (d.direction==-1).all()


def test_gng_source_removals():
    d,q,p = import_module("49zzey_lal119").audit()
    compare("ey-sensitivity ey-inhibition ey-paths",[d,q,p])
    assert not p.usable.any() and len(p)==5 and (d[d.scope=="gng"].fraction>.5).all()


def test_active_region_controls():
    s = import_module("49zzez_active").audit(**replay("ez-replay"))
    compare("ez-summary",[s])
    assert len(s)==207 and not s.passed.any() and (s.n==0).sum()==3


def test_independent_transfer():
    d,s = import_module("49zzfa_transfer").audit(read("fa-contacts"),**replay("fa-replay"))
    compare("fa-scores fa-summary",[d,s])
    assert len(d)==12 and len(s)==6 and s[s.group=="CB0573"].passed.all()
    assert set(s[s.passed].group)=={"distance_two","GNG","LAL119","CB0573"}
    assert not read("fa-contacts").spikes.any()
