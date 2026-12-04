# MCP | Selective failover under partial packet loss

**Project summary by Philip Akekudaga**

A link can stay up and carry most traffic normally while dropping packets from one traffic class. If the controller moves everything off the link, it also moves traffic that was getting through. I wanted to see whether a switch could move just the affected class, and how to check that the other classes stayed where they were.

## What I tested

I built a P4 prototype on Intel Tofino-1 with a Python controller. In the lab, I introduced gaps in one class while three other classes continued using the same primary path. I checked which path actually carried each class after failover. I also used switch timestamps to measure the interval between detection and the first packet sent on the backup.

| Question | Hardware observation |
| --- | --- |
| Which traffic moved? | The affected class went to the backup. All three healthy classes stayed on the primary path. |
| How quickly did forwarding change? | The median interval from the detected gap to the first rerouted packet was **5 ms**. |

## What the measurement covers

The clock starts when the switch observes a gap. Any time between the first lost packet and that observation falls outside the 5 ms figure. The test also depended on some packets continuing to arrive so that a gap could be observed. A complete outage and the decision to move traffic safely back to the primary path are separate questions.

## Code and figure

![Four traffic classes and the measured failover interval](results.png)

The first panel follows four test classes through failover. Each class carried 2,000 test packets. The totals exclude a separate background packet on one healthy class. The second panel shows the observed minimum, median and maximum time from the gap event to the first rerouted packet. The points summarize the measurements; their spacing does not describe the distribution of individual trials.

[Python analysis](analyze_results.py) · [Forwarding observations](paths.csv) · [Switch-clock timing](timing.csv)

The script reads the included aggregate measurements, prints the results and redraws the figure. From this directory, with Python 3 and Matplotlib installed, run:

```sh
python analyze_results.py
```
