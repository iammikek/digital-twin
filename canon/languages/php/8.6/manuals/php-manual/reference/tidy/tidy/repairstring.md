<!-- Source: PHP Documentation, php/doc-en, reference/tidy/tidy/repairstring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

tidy::repairString

tidy_repair_string

Repair a string using an optionally provided configuration file

# Description

    string tidy::repairString(string $string, [array $config = null], [string $encoding = null])

    string tidy_repair_string(string $string, [array $config = null], [string $encoding = null])

Repairs the given string.

# Parameters

`string`  
The data to be repaired.

`config`  
The config `config` can be passed either as an array or as a string. If a string is passed, it is interpreted as the name of the configuration file, otherwise, it is interpreted as the options themselves.

Check <https://api.html-tidy.org/#quick-reference> for an explanation about each option.

`encoding`  
The `encoding` parameter sets the encoding for input/output documents. The possible values for encoding are: `ascii`, `latin0`, `latin1`, `raw`, `utf8`, `iso2022`, `mac`, `win1252`, `ibm858`, `utf16`, `utf16le`, `utf16be`, `big5`, and `shiftjis`.

# Return Values

Returns the repaired string, .

# Changelog

| Version | Description                                                     |
|---------|-----------------------------------------------------------------|
| 8.0.0   | tidy::repairString is a static method now.                      |
| 8.0.0   | `config` and `encoding` are nullable now.                       |
| 8.0.0   | This function no longer accepts the `useIncludePath` parameter. |

# Examples

<div class="example">

<div class="title">

`tidy::repairString` example

</div>

```
<?php
ob_start();
?>

<html>
  <head>
    <title>test</title>
  </head>
  <body>
    <p>error</i>
  </body>
</html>

<?php

$buffer = ob_get_clean();
$tidy = new tidy();
$clean = $tidy->repairString($buffer);

echo $clean;
?>

    
```

    <html>
    <head>
    <title>test</title>
    </head>
    <body>
    <p>error</p>
    </body>
    </html>

        

</div>

# See Also

tidy::parseFile

tidy::parseString

tidy::repairFile
