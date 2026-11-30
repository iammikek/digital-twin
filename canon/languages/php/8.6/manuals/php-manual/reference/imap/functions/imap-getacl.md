<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-getacl.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_getacl

Gets the ACL for a given mailbox

# Description

    array imap_getacl(IMAP\Connection $imap, string $mailbox)

Gets the ACL for a given mailbox.

# Parameters

`mailbox`  
The mailbox name, see `imap_open` for more information

# Return Values

Returns an associative array of "folder" =\> "acl" pairs, .

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`imap_getacl` example

</div>

```
<?php

print_r(imap_getacl($imap, 'user.joecool'));

?>

    
```

    Array
    (
        [asubfolder] => lrswipcda
        [anothersubfolder] => lrswipcda
    )

        

</div>

# Notes

This function is currently only available to users of the c-client2000 or greater library.

# See Also

`imap_setacl`
