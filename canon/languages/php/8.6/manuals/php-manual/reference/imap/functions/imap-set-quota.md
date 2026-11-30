<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-set-quota.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_set_quota

Sets a quota for a given mailbox

# Description

    bool imap_set_quota(IMAP\Connection $imap, string $quota_root, int $mailbox_size)

Sets an upper limit quota on a per mailbox basis.

# Parameters

`quota_root`  
The mailbox to have a quota set. This should follow the IMAP standard format for a mailbox: `user.name`.

`mailbox_size`  
The maximum size (in KB) for the `quota_root`

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`imap_set_quota` example

</div>

```
<?php
$mbox = imap_open("{imap.example.org:143}", "mailadmin", "password");

if (!imap_set_quota($mbox, "user.kalowsky", 3000)) {
    echo "Error in setting quota\n";
    return;
}

imap_close($mbox);
?>

    
```

</div>

# Notes

This function is currently only available to users of the c-client2000 or greater library.

The given `imap` must be opened as the mail administrator, other wise this function will fail.

# See Also

`imap_open`, `imap_get_quota`
