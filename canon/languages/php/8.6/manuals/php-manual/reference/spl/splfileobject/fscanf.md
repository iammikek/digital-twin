<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileobject/fscanf.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileObject::fscanf

Parses input from file according to a format

# Description

    array SplFileObject::fscanf(string $format, mixed $vars)

Reads a line from the file and interprets it according to the specified `format`.

Any whitespace in the `format` string matches any whitespace in the line from the file. This means that even a tab (`\t`) in the format string can match a single space character in the input stream.

# Parameters

`vars`  
The optional assigned values.

# Return Values

If only one parameter is passed to this method, the values parsed will be returned as an `array`. Otherwise, if optional parameters are passed, the method will return the number of assigned values. The optional parameters must be passed by reference.

If there are more substrings expected in the `format` than there are available in the line read from the file, `null` will be returned.

When optional parameters are used and the end of the line read from the file is reached before any value has been parsed, `-1` is returned.

# Examples

<div class="example">

<div class="title">

SplFileObject::fscanf example

</div>

```
<?php
$file = new SplFileObject("misc.txt");
while ($userinfo = $file->fscanf("%s %s %s")) {
   list ($name, $profession, $countrycode) = $userinfo;
   // Do something with $name $profession $countrycode
}
?>

   
```

Contents of users.txt

```
javier   argonaut    pe
hiroshi  sculptor    jp
robert   slacker     us
luigi    florist     it

   
```

</div>

# See Also

fscanf

sscanf

printf

sprintf
