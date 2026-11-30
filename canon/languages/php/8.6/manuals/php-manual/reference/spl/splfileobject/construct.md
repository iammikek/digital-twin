<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileobject/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileObject::\_\_construct

Construct a new file object

# Description

<div data-wrapper="1" role="SplFileObject">

public

</div>

<div data-wrapper="1" role="SplFileObject">

SplFileObject::\_\_construct

</div>

<div data-wrapper="1" role="SplFileObject">

string

</div>

<div data-wrapper="1" role="SplFileObject">

filename

</div>

<div data-wrapper="1" role="SplFileObject">

string

</div>

<div data-wrapper="1" role="SplFileObject">

mode

</div>

<div data-wrapper="1" role="SplFileObject">

"r"

</div>

<div data-wrapper="1" role="SplFileObject">

bool

</div>

<div data-wrapper="1" role="SplFileObject">

useIncludePath

</div>

<div data-wrapper="1" role="SplFileObject">

false

</div>

<div data-wrapper="1" role="SplFileObject">

resource

</div>

<div data-wrapper="1" role="SplFileObject">

null

</div>

<div data-wrapper="1" role="SplFileObject">

context

</div>

<div data-wrapper="1" role="SplFileObject">

null

</div>

Construct a new file object.

# Parameters

`filename`  
The file to read.

`mode`  
The mode in which to open the file. See `fopen` for a list of allowed modes.

`useIncludePath`  
Whether to search in the [include_path](#ini.include-path) for `filename`.

`context`  
A valid context resource created with `stream_context_create`.

# Errors/Exceptions

Throws a `RuntimeException` if the `filename` cannot be opened.

Throws a `LogicException` if the `filename` is a directory.

# Examples

<div class="example">

<div class="title">

SplFileObject::\_\_construct example

</div>

This example opens the current file and iterates over its contents line by line.

```
<?php
$file = new SplFileObject(__FILE__);
foreach ($file as $line_num => $line) {
    echo "Line $line_num is $line";
}
?>

    
```

    Line 0 is <?php
    Line 1 is $file = new SplFileObject(__FILE__);
    Line 2 is foreach ($file as $line_num => $line) {
    Line 3 is     echo "Line $line_num is $line";
    Line 4 is }
    Line 5 is ?>

        

</div>

# See Also

SplFileInfo::openFile, `fopen`
