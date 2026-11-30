<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-is-open.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_is_open

Check if the

IMAP

stream is still valid

# Description

    bool imap_is_open(IMAP\Connection $imap)

Check if the IMAP stream is still valid.

# Parameters

# Return Values

Returns `true` if the stream is still valid, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`imap_is_open` example

</div>

```
<?php
$mbox = imap_open("{imap.example.org:143}INBOX", "username", "password") or die(implode(", ", imap_errors()));
imap_is_open($mbox);
// ...
?>

    
```

</div>
