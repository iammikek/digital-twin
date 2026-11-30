<!-- Source: PHP Documentation, php/doc-en, reference/rnp/functions/rnp-dump-packets.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rnp_dump_packets

Dump OpenPGP packets stream information in humand-readable format

# Description

    string rnp_dump_packets(string $input, int $flags)

# Parameters

`input`  
Input string containing OpenPGP data, either in binary or ASCII-armored format.

`flags`  
See `RNP_DUMP_*` predefined constants.

# Return Values

Text describing packet sequence.
