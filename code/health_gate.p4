// Philip Akekudaga | MCP. Excerpt from the ingress control on Tofino-1.
    action sublink_reroute(bit<16> alt_spray) { md.spray_idx = alt_spray; }

    table tbl_health_gate {
        key = {
            md.src_leaf  : exact;
            md.dst_leaf  : exact;
            md.spray_idx : exact;
            md.ctx       : exact;
        }
        actions = { sublink_reroute; @defaultonly NoAction; }
        size    = 256;
        const default_action = NoAction();
    }
