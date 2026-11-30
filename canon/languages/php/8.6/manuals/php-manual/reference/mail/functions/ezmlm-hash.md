<!-- Source: PHP Documentation, php/doc-en, reference/mail/functions/ezmlm-hash.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ezmlm_hash

Calculate the hash value needed by EZMLM

# Description

    int ezmlm_hash(string $addr)

`ezmlm_hash` calculates the hash value needed when keeping EZMLM mailing lists in a MySQL database.

# Parameters

`addr`  
The email address that's being hashed.

# Return Values

The hash value of `addr`.

# Changelog

| Version | Description |
|---------|-------------|
| 8.0.0   |             |
| 7.2.0   |             |

# Examples

<div class="example">

<div class="title">

Calculating the hash and subscribing a user

</div>

```
<?php

$user = "joecool@example.com";
$hash = ezmlm_hash($user);
$query = sprintf("INSERT INTO sample VALUES (%s, '%s')", $hash, $user);
$db->query($query); // using PHPLIB db interface

?>

    
```

</div>
