<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-encoding-aliases.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_encoding_aliases

Get aliases of a known encoding type

# Description

    array mb_encoding_aliases(string $encoding)

Returns an array of aliases for a known `encoding` type.

# Parameters

`encoding`  
The encoding type being checked, for aliases.

# Return Values

Returns a numerically indexed array of encoding aliases.

# Errors/Exceptions

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`mb_encoding_aliases` example

</div>

```
<?php
$encoding        = 'ASCII';
$known_encodings = mb_list_encodings();

if (in_array($encoding, $known_encodings)) {

    $aliases = mb_encoding_aliases($encoding);
    print_r($aliases);

} else {

    echo "Unknown ($encoding) encoding.\n";

}
?>

   
```

    Array
    (
        [0] => ANSI_X3.4-1968
        [1] => iso-ir-6
        [2] => ANSI_X3.4-1986
        [3] => ISO_646.irv:1991
        [4] => US-ASCII
        [5] => ISO646-US
        [6] => us
        [7] => IBM367
        [8] => cp367
        [9] => csASCII
    )

       

</div>

# See Also

`mb_list_encodings`
