<!-- Source: PHP Documentation, php/doc-en, reference/wddx/functions/wddx-packet-start.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

wddx_packet_start

Starts a new WDDX packet with structure inside it

# Description

    resource wddx_packet_start([string $comment])

Start a new WDDX packet for incremental addition of variables. It automatically creates a structure definition inside the packet to contain the variables.

# Parameters

`comment`  
An optional comment string.

# Return Values

Returns a packet ID for use in later functions, or `false` on error.
