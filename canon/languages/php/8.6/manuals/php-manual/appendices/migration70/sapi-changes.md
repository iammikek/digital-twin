<!-- Source: PHP Documentation, php/doc-en, appendices/migration70/sapi-changes.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Changes in SAPI Modules

## [FPM](#book.fpm)

### Unqualified [listen](#listen) ports now listen on both IPv4 and IPv6

In PHP 5, a [listen](#listen) directive with only a port number would listen on all interfaces, but only on IPv4. PHP 7 will now accept requests made via both IPv4 and IPv6.

This does not affect directives which include specific IP addresses; these will continue to only listen on that address and protocol.
