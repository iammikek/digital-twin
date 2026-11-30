<!-- Source: PHP Documentation, php/doc-en, reference/varnish/varnishadmin/banurl.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

VarnishAdmin::banUrl

Ban an URL using a VCL expression

# Description

    int VarnishAdmin::banUrl(string $vcl_regex)

# Parameters

`vcl_regex`  
URL regular expression in PCRE compatible syntax. It's based on the ban.url varnish command.

# Return Values

Returns the varnish command status.
