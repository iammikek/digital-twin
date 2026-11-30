<!-- Source: PHP Documentation, php/doc-en, reference/hash/functions/hash-update-stream.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

hash_update_stream

Pump data into an active hashing context from an open stream

# Description

    int hash_update_stream(HashContext $context, resource $stream, [int $length = -1])

# Parameters

`context`  
Hashing context returned by `hash_init`.

`stream`  
Open file handle as returned by any stream creation function.

`length`  
Maximum number of characters to copy from `stream` into the hashing context.

# Return Values

Actual number of bytes added to the hashing context from `stream`.

# Changelog

| Version | Description                               |
|---------|-------------------------------------------|
| 7.2.0   | Accept `HashContext` instead of resource. |

# Examples

<div class="example">

<div class="title">

`hash_update_stream` example

</div>

```
<?php
$fp = tmpfile();
fwrite($fp, 'jumped over the lazy dog.');
rewind($fp);

$ctx = hash_init('sha256');
hash_update($ctx, 'The quick brown fox ');
hash_update_stream($ctx, $fp);
echo hash_final($ctx);
?>

    
```

    68b1282b91de2c054c36629cb8dd447f12f096d3e3c587978dc2248444633483

        

</div>

# See Also

`hash_init`, `hash_update`, `hash_final`
