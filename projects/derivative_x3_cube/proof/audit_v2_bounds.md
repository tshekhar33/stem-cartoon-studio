```
bounds audit: 2283 samples, 15 distinct findings
OVERLAP      count.3 / eq.title: 3 samples, 20.9s-21.1s
OVERLAP      count.label / eq.title: 3 samples, 20.9s-21.1s
OVERLAP      count.6 / eq.title: 2 samples, 20.9s-21.0s
OVERLAP      f2.prefix / f3.prefix: 1 samples, 195.7s-195.7s
TIGHT        readout.gain / count.3: 2 samples, 18.5s-18.6s
TIGHT        count.3 / count.label: 25 samples, 18.7s-21.1s
TIGHT        table.head.0.01 / table.tail.0.01: 201 samples, 80.1s-109.0s
TIGHT        table.head.0.001 / table.tail.0.001: 166 samples, 83.6s-109.0s
TIGHT        table.head.0.0001 / table.tail.0.0001: 142 samples, 86.0s-109.0s
TIGHT        table.head.0.0001 / table.final: 128 samples, 96.4s-109.1s
TIGHT        table.head.0.01 / table.tail.0.001: 126 samples, 96.5s-109.0s
TIGHT        table.tail.0.01 / table.head.0.001: 126 samples, 96.5s-109.0s
TIGHT        table.head.0.001 / table.tail.0.0001: 126 samples, 96.5s-109.0s
TIGHT        table.tail.0.001 / table.head.0.0001: 126 samples, 96.5s-109.0s
TIGHT        table.tail.0.0001 / table.final: 126 samples, 96.5s-109.0s
```
