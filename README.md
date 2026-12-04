# MCP | Selective failover under partial packet loss

**Project summary by Philip Akekudaga**

[P4 forwarding and C++ simulation excerpts](code/) | [Original monitoring-policy plot](results.png)

A link can stay up and carry most traffic normally while dropping packets from one traffic class. If the controller moves everything off the link, it also moves traffic that was getting through. I wanted to see whether a switch could move just the affected class, and how to check that the other classes stayed where they were.

## What I tested

I built a P4 prototype on Intel Tofino-1 with a Python controller. In the lab, I introduced gaps in one class while three other classes continued using the same primary path. I checked which path actually carried each class after failover. I also used switch timestamps to measure the interval between detection and the first packet sent on the backup.

| Question | Hardware observation |
| --- | --- |
| Which traffic moved? | The affected class went to the backup. All three healthy classes stayed on the primary path. |
| How quickly did forwarding change? | The median interval from the detected gap to the first rerouted packet was **5 ms**. |

## What the measurement covers

The clock starts when the switch observes a gap. Any time between the first lost packet and that observation falls outside the 5 ms figure. The test also depended on some packets continuing to arrive so that a gap could be observed. A complete outage and the decision to move traffic safely back to the primary path are separate questions.

## Hardware results

[Forwarding observations](paths.csv) and [switch-clock timing](timing.csv) summarize the Tofino tests. The affected class sent 2,000 test packets over the backup. Each of the three healthy classes sent 2,000 over the primary. These counts exclude one background packet. Run the [Python analysis](analyze_results.py) with `python analyze_results.py` to check the paths and read the minimum, median and maximum measured intervals.

## Separate experiment: choosing what to monitor

![Average monitoring reward for seven policies across nine traffic scenarios](results.png)

This is the original Python-generated figure from a software experiment on choosing network measurements. Each column is a policy, each row is a traffic scenario, and a higher score means better performance on the monitoring objective. Fixed MCP scored highest under steady traffic (0.576). The adaptive MCP policy scored highest during a flash crowd (0.565). Sketch-only monitoring led under resource pressure (0.438).

The heatmap comes from the controller's dry-run evaluation. The original Matplotlib script read the experiment summaries and plotted their average rewards. The 5 ms failover measurement above comes from a separate test on Tofino hardware.
