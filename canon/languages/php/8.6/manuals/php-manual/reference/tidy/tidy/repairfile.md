<!-- Source: PHP Documentation, php/doc-en, reference/tidy/tidy/repairfile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

tidy::repairFile

tidy_repair_file

Repair a file and return it as a string

# Description

    string tidy::repairFile(string $filename, [array $config = null], [string $encoding = null], [bool $useIncludePath = false])

    string tidy_repair_file(string $filename, [array $config = null], [string $encoding = null], [bool $useIncludePath = false])

Repairs the given file and returns it as a string.

# Parameters

`filename`  
The file to be repaired.

`config`  
The config `config` can be passed either as an array or as a string. If a string is passed, it is interpreted as the name of the configuration file, otherwise, it is interpreted as the options themselves.

Check http://tidy.sourceforge.net/docs/quickref.html for an explanation about each option.

`encoding`  
The `encoding` parameter sets the encoding for input/output documents. The possible values for encoding are: `ascii`, `latin0`, `latin1`, `raw`, `utf8`, `iso2022`, `mac`, `win1252`, `ibm858`, `utf16`, `utf16le`, `utf16be`, `big5`, and `shiftjis`.

`useIncludePath`  
Search for the file in the [include_path](#ini.include-path).

# Return Values

Returns the repaired contents as a string, .

# Changelog

| Version | Description                               |
|---------|-------------------------------------------|
| 8.0.0   | tidy::repairFile is a static method now.  |
| 8.0.0   | `config` and `encoding` are nullable now. |

# Examples

<div class="example">

<div class="title">

`tidy::repairFile` example

</div>

```
<?php
$file = 'file.html';

$tidy = new tidy();
$repaired = $tidy->repairfile($file);
rename($file, $file . '.bak');

file_put_contents($file, $repaired);
?>

    
```

</div>

# See Also

tidy::parseFile

tidy::parseString

tidy::repairString
