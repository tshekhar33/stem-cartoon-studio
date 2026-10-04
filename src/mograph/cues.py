"""Narration cue sheet: sentence ids, [[tag]] word cues and per-word times from audio/timing.json."""
import json, re

class Cues:
    def __init__(self, path):
        d = json.load(open(path))
        self.data = d
        self.s = {x["id"]: x for x in d["sentences"]}
        self.tags = {}
        for x in d["sentences"]:
            for k, v in x["cues"].items():
                assert k not in self.tags, f"duplicate cue tag {k}"
                self.tags[k] = v
        self.duration = d["duration"]
        self.narration_end = d["narration_end"]
    def __call__(self, name):
        """cue('push') -> time of a tagged word; cue('h3') -> sentence start."""
        if name in self.tags: return self.tags[name]
        return self.s[name]["start"]
    def start(self, sid): return self.s[sid]["start"]
    def end(self, sid): return self.s[sid]["end"]
    def words(self, sid):
        return [(w["t0"], w["t1"], re.sub(r"[^\w\-]", "", w["w"]).lower()) for w in self.s[sid]["words"]]
    def word_time(self, sid, word, nth=0):
        hits = [t0 for t0, t1, w in self.words(sid) if w == word]
        return hits[nth]
