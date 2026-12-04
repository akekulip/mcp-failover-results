# MCP implementation excerpts

Philip Akekudaga

[Selective forwarding table (P4)](health_gate.p4). An ingress table matches the source leaf, destination leaf, selected path and traffic class. A matching entry selects an alternate path. When there is no entry, the packet keeps its original path. In the experiment the controller installed a rule for the affected class while three healthy classes kept using the primary path.

The excerpt shows the forwarding decision inside the Tofino control. The Python controller and the timing measurements are separate parts of the experiment.

[HTSim measurement observer (C++)](measurement_observer.cpp). At the end of a simulation epoch, this method writes one observation for the external scheduling policy: the epoch number, followed by the link index and changes in packets transmitted and dropped. The original method is reproduced with a small standalone declaration. This sample demonstrates the simulation interface; the 5 ms failover timing comes from the separate hardware test.
