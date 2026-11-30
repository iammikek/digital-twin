<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-list.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_list

Read the list of mailboxes

# Description

    array imap_list(IMAP\Connection $imap, string $reference, string $pattern)

Read the list of mailboxes.

# Parameters

`reference`  
`reference` should normally be just the server specification as described in `imap_open`.

`pattern`  

# Return Values

Returns an array containing the names of the mailboxes or `false` in case of failure.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`imap_list` example

</div>

```
<?php
$mbox = imap_open("{imap.example.org}", "username", "password", OP_HALFOPEN)
      or die("can't connect: " . imap_last_error());

$list = imap_list($mbox, "{imap.example.org}", "*");
if (is_array($list)) {
    foreach ($list as $val) {
        echo imap_utf7_decode($val) . "\n";
    }
} else {
    echo "imap_list failed: " . imap_last_error() . "\n";
}

imap_close($mbox);
?>

    
```

</div>

# See Also

`imap_getmailboxes`, `imap_lsub`
