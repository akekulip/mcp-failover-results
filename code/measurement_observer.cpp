// Philip Akekudaga (akekulip), MCP/Hawk HTSim measurement experiments.
// The observe() definition below is verbatim from htsim/sim/mcp.cpp, lines
// 59-65 at ef6d591d97754c840857365b876a31a9700d120b (26 August 2026).
// It emits one observation per simulation epoch to an external policy. Each
// triple identifies a probed link and its transmitted-packet and loss deltas.
// The small declarations above the method replace simulator dependencies so
// this excerpt can be compiled on its own. Hardware results use a separate path.
//
// Source tree license (LICENSE-Transport-WG.txt)
// BSD 2-Clause License
//
// Copyright (c) 2025 Ultra Ethernet Consortium
//
// Redistribution and use in source and binary forms, with or without
// modification, are permitted provided that the following conditions are met:
//
// 1. Redistributions of source code must retain the above copyright notice, this
//    list of conditions and the following disclaimer.
//
// 2. Redistributions in binary form must reproduce the above copyright notice,
//    this list of conditions and the following disclaimer in the documentation
//    and/or other materials provided with the distribution.
//
// THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
// AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
// IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
// DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
// FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
// DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
// SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
// CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
// OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
// OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

#include <cstddef>
#include <cstdint>
#include <ostream>
#include <vector>

using std::size_t;
using std::uint32_t;
using std::uint64_t;
using std::vector;

struct McpObs {
    uint32_t idx;
    uint64_t dtx;
    uint64_t ddrop;
};

class ExternScheduler {
public:
    explicit ExternScheduler(std::ostream& output) : _out(output) {}
    void observe(uint32_t epoch, const vector<McpObs>& obs);

private:
    std::ostream& _out;
};

void
ExternScheduler::observe(uint32_t epoch, const vector<McpObs>& obs) {
    _out << "O " << epoch;
    for (size_t i = 0; i < obs.size(); i++)
        _out << " " << obs[i].idx << ":" << obs[i].dtx << ":" << obs[i].ddrop;
    _out << "\n" << std::flush;
}
