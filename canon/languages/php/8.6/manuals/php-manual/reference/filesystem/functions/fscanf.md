<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/fscanf.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fscanf

Parses input from a file according to a format

# Description

    array fscanf(resource $stream, string $format, mixed $vars)

The function `fscanf` is similar to `sscanf`, but it takes its input from a file associated with `stream` and interprets the input according to the specified `format`.

Any whitespace in the format string matches any whitespace in the input stream. This means that even a tab (`\t`) in the format string can match a single space character in the input stream.

Each call to `fscanf` reads one line from the file.

# Parameters

`stream`  

`vars`  
The optional assigned values.

# Return Values

If only two parameters were passed to this function, the values parsed will be returned as an `array`. Otherwise, if optional parameters are passed, the function will return the number of assigned values. The optional parameters must be passed by reference.

If there are more substrings expected in the `format` than there are available within `string`, `null` will be returned. On other errors, `false` will be returned.

When optional parameters are used and the end of the input read from `stream` is reached before any value has been parsed, `-1` is returned.

# Examples

<div class="example">

<div class="title">

`fscanf` Example

</div>

```
<?php
$handle = fopen("users.txt", "r");
while ($userinfo = fscanf($handle, "%s\t%s\t%s\n")) {
    list ($name, $profession, $countrycode) = $userinfo;
    //... do something with the values
}
fclose($handle);
?>

   
```

</div>

<div class="example">

<div class="title">

Contents of users.txt

</div>

```
javier  argonaut        pe
hiroshi sculptor        jp
robert  slacker us
luigi   florist it

   
```

</div>

# See Also

fread

fgets

fgetss

sscanf

printf

sprintf
