<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-setacl.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_setacl

Sets the ACL for a given mailbox

# Description

    bool imap_setacl(IMAP\Connection $imap, string $mailbox, string $user_id, string $rights)

Sets the ACL for a giving mailbox.

# Parameters

`mailbox`  
The mailbox name, see `imap_open` for more information

`user_id`  
The user to give the rights to.

`rights`  
The rights to give to the user. Passing an empty string will delete acl.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Notes

This function is currently only available to users of the c-client2000 or greater library.

# See Also

`imap_getacl`
