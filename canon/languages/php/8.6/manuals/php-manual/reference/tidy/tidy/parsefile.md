<!-- Source: PHP Documentation, php/doc-en, reference/tidy/tidy/parsefile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

tidy::parseFile

tidy_parse_file

Parse markup in file or URI

# Description

    bool tidy::parseFile(string $filename, [array $config = null], [string $encoding = null], [bool $useIncludePath = false])

    tidy tidy_parse_file(string $filename, [array $config = null], [string $encoding = null], [bool $useIncludePath = false])

Parses the given file.

# Parameters

`filename`  
If the `filename` parameter is given, this function will also read that file and initialize the object with the file, acting like `tidy_parse_file`.

`config`  
The config `config` can be passed either as an array or as a string. If a string is passed, it is interpreted as the name of the configuration file, otherwise, it is interpreted as the options themselves.

For an explanation about each option, see <https://api.html-tidy.org/#quick-reference>.

`encoding`  
The `encoding` parameter sets the encoding for input/output documents. The possible values for encoding are: `ascii`, `latin0`, `latin1`, `raw`, `utf8`, `iso2022`, `mac`, `win1252`, `ibm858`, `utf16`, `utf16le`, `utf16be`, `big5`, and `shiftjis`.

`useIncludePath`  
Search for the file in the [include_path](#ini.include-path).

# Return Values

tidy::parseFile returns `true` on success. `tidy_parse_file` returns a new `tidy` instance on success. Both the method and the function return `false` on failure.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | Now throws a ValueError if `config` contains an unknown option or attempts to set a read-only one, and a TypeError if a configuration key is not a string, or if an option does not accept the given value. |
| 8.0.0 | `config` and `encoding` are nullable now. |

# Examples

<div class="example">

<div class="title">

`tidy::parseFile` example

</div>

```
<?php
$tidy = new tidy();
$tidy->parseFile('file.html');

$tidy->cleanRepair();

if(!empty($tidy->errorBuffer)) {
    echo "The following errors or warnings occurred:\n";
    echo $tidy->errorBuffer;
}
?>

    
```

</div>

# See Also

tidy::parseString

tidy::repairFile

tidy::repairString
