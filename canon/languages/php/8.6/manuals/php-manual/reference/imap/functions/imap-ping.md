<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-ping.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_ping

Check if the IMAP stream is still active

# Description

    bool imap_ping(IMAP\Connection $imap)

`imap_ping` pings the stream to see if it's still active. It may discover new mail; this is the preferred method for a periodic "new mail check" as well as a "keep alive" for servers which have inactivity timeout.

# Parameters

# Return Values

Returns `true` if the stream is still alive, `false` otherwise.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`imap_ping` Example

</div>

```
<?php

$imap = imap_open("{imap.example.org}", "mailadmin", "password");

// after some sleeping
if (!imap_ping($imap)) {
    // do some stuff to reconnect
}

?>

    
```

</div>
