```
bounds audit: 2283 samples, 66 distinct findings
OVERLAP      count.3 / eq.title: 3 samples, 20.9s-21.1s
OVERLAP      count.label / eq.title: 3 samples, 20.9s-21.1s
OVERLAP      count.6 / eq.title: 3 samples, 20.9s-21.1s
OVERLAP      readout.gain / eq.title: 1 samples, 25.4s-25.4s
OVERLAP      dim.side / dim.slab_b: 240 samples, 26.9s-50.8s
OVERLAP      readout.gain / label.speck: 47 samples, 64.7s-69.3s
OVERLAP      nudge.value.0 / nudge.value.1: 2 samples, 83.8s-83.9s
OVERLAP      chart.fac.SLABS / chart.fac.RODS: 29 samples, 93.2s-96.0s
OVERLAP      chart.fac.SLABS / chart.fac.SPECK: 9 samples, 95.2s-96.0s
OVERLAP      chart.fac.RODS / chart.fac.SPECK: 9 samples, 95.2s-96.0s
OVERLAP      nudge.value.1 / nudge.value.2: 3 samples, 96.8s-97.0s
OVERLAP      nudge.label / nudge.value.1: 1 samples, 97.0s-97.0s
OVERLAP      dim.x.bottom / dim.x.left: 38 samples, 125.0s-128.7s
OVERLAP      plate.x1 / plate.x2: 15 samples, 129.5s-130.9s
OVERLAP      plate.x1 / plate.dx: 9 samples, 130.1s-130.9s
OVERLAP      plate.x2 / plate.dx: 9 samples, 130.1s-130.9s
OVERLAP      readout.gain / face.x2.3: 66 samples, 151.9s-158.4s
OVERLAP      readout.volume / ro.slope: 99 samples, 167.3s-177.1s
OVERLAP      readout.volume / ro.slope.label: 98 samples, 167.4s-177.1s
OVERLAP      readout.gain / ro.slabs: 92 samples, 168.0s-177.1s
OVERLAP      graph.slope / graph.slope.label: 72 samples, 170.0s-177.1s
OVERLAP      readout.gain / face.area.3: 63 samples, 170.8s-177.0s
OVERLAP      readout.gain / rect.v: 142 samples, 214.1s-228.2s
SAFE         dim.side: 498 samples, 1.1s-50.8s
SAFE         dim.slab_b: 240 samples, 26.9s-50.8s
SAFE         chart.fac.SLABS: 74 samples, 88.7s-96.0s
SAFE         chart.fac.RODS: 29 samples, 93.2s-96.0s
SAFE         chart.fac.SPECK: 9 samples, 95.2s-96.0s
SAFE         dim.x.bottom: 40 samples, 124.8s-128.7s
SAFE         dim.x.left: 38 samples, 125.0s-128.7s
SAFE         plate.x1: 22 samples, 128.8s-130.9s
SAFE         plate.x2: 15 samples, 129.5s-130.9s
SAFE         plate.dx: 9 samples, 130.1s-130.9s
TIGHT        readout.gain / count.3: 27 samples, 18.5s-21.1s
TIGHT        count.3 / count.label: 25 samples, 18.7s-21.1s
TIGHT        readout.gain / count.6: 15 samples, 19.7s-21.1s
TIGHT        bar.callout / bar.callout.sub: 283 samples, 47.3s-75.6s
TIGHT        bar.speck / bar.speck.sub: 111 samples, 64.6s-75.6s
TIGHT        calc.sum.all / calc.total: 51 samples, 70.7s-75.7s
TIGHT        nudge.label / nudge.value.0: 77 samples, 76.3s-83.9s
TIGHT        table.head.0.01 / table.tail.0.01: 201 samples, 80.1s-109.0s
TIGHT        table.head.0.001 / table.tail.0.001: 166 samples, 83.6s-109.0s
TIGHT        nudge.label / nudge.value.1: 131 samples, 83.9s-96.9s
TIGHT        table.head.0.0001 / table.tail.0.0001: 142 samples, 86.0s-109.0s
TIGHT        table.nudge.0.01 / table.nudge.0.001: 216 samples, 87.6s-109.1s
TIGHT        table.head.0.01 / table.head.0.001: 216 samples, 87.6s-109.1s
TIGHT        table.nudge.0.001 / table.nudge.0.0001: 216 samples, 87.6s-109.1s
TIGHT        table.head.0.001 / table.head.0.0001: 216 samples, 87.6s-109.1s
TIGHT        table.head.0.0001 / table.final: 128 samples, 96.4s-109.1s
TIGHT        table.head.0.01 / table.tail.0.001: 126 samples, 96.5s-109.0s
TIGHT        table.tail.0.01 / table.head.0.001: 126 samples, 96.5s-109.0s
TIGHT        table.tail.0.01 / table.tail.0.001: 126 samples, 96.5s-109.0s
TIGHT        table.head.0.001 / table.tail.0.0001: 126 samples, 96.5s-109.0s
TIGHT        table.tail.0.001 / table.head.0.0001: 126 samples, 96.5s-109.0s
TIGHT        table.tail.0.001 / table.tail.0.0001: 126 samples, 96.5s-109.0s
TIGHT        table.tail.0.0001 / table.final: 126 samples, 96.5s-109.0s
TIGHT        nudge.label / nudge.value.2: 123 samples, 96.9s-109.1s
TIGHT        count.six / count.six.label: 142 samples, 109.9s-124.0s
TIGHT        readout.volume / tag.scale: 332 samples, 125.4s-158.5s
TIGHT        eq.ledger.3.lhs / eq.ledger.3.keep: 148 samples, 144.1s-158.8s
TIGHT        eq.ledger.3.keep / eq.ledger.3.ghost: 55 samples, 144.1s-149.5s
TIGHT        ro.slope.label / ro.slope: 98 samples, 167.4s-177.1s
TIGHT        ro.slabs.label / ro.slabs: 91 samples, 168.1s-177.1s
TIGHT        readout.gain / face.area.3: 2 samples, 170.6s-170.7s
TIGHT        readout.gain / rect.dv: 54 samples, 214.4s-227.2s
TIGHT        readout.volume / rect.dv: 41 samples, 215.7s-228.2s
```
