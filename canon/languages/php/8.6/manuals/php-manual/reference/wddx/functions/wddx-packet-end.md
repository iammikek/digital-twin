<!-- Source: PHP Documentation, php/doc-en, reference/wddx/functions/wddx-packet-end.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

wddx_packet_end

Ends a WDDX packet with the specified ID

# Description

    string wddx_packet_end(resource $packet_id)

Ends and returns the given WDDX packet.

# Parameters

`packet_id`  
A WDDX packet, returned by `wddx_packet_start`.

# Return Values

Returns the string containing the WDDX packet.
