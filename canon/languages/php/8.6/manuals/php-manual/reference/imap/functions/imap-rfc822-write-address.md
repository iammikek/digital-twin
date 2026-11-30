<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-rfc822-write-address.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_rfc822_write_address

Returns a properly formatted email address given the mailbox, host, and personal info

# Description

    string imap_rfc822_write_address(string $mailbox, string $hostname, string $personal)

Returns a properly formatted email address as defined in [RFC2822](https://datatracker.ietf.org/doc/html/rfc2822) given the needed information.

# Parameters

`mailbox`  
The mailbox name, see `imap_open` for more information

`hostname`  
The email host part

`personal`  
The name of the account owner

# Return Values

Returns a string properly formatted email address as defined in [RFC2822](https://datatracker.ietf.org/doc/html/rfc2822), .

# Examples

<div class="example">

<div class="title">

`imap_rfc822_write_address` example

</div>

```
<?php
echo imap_rfc822_write_address("hartmut", "example.com", "Hartmut Holzgraefe");
?>

    
```

    Hartmut Holzgraefe <hartmut@example.com>

        

</div>
