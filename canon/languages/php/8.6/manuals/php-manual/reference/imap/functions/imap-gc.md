<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-gc.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_gc

Clears IMAP cache

# Description

    true imap_gc(IMAP\Connection $imap, int $flags)

Purges the cache of entries of a specific type.

# Parameters

`flags`  
Specifies the cache to purge. It may one or a combination of the following constants: `IMAP_GC_ELT` (message cache elements), `IMAP_GC_ENV` (envelope and bodies), `IMAP_GC_TEXTS` (texts).

# Return Values

# Errors/Exceptions

Throws a `ValueError` if `flags` is invalid.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | A `ValueError` is now thrown on invalid `flags` parameter values. Previously, a warning was emitted and the function returned `false`. |

# Examples

<div class="example">

<div class="title">

`imap_gc` example

</div>

```
<?php

$mbox = imap_open("{imap.example.org:143}", "username", "password");

imap_gc($mbox, IMAP_GC_ELT);

?>

    
```

</div>
