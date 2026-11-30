<!-- Source: PHP Documentation, php/doc-en, reference/stream/functions/stream-wrapper-register.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stream_wrapper_register

Register a URL wrapper implemented as a PHP class

# Description

    bool stream_wrapper_register(string $protocol, string $class, [int $flags = 0])

Allows you to implement your own protocol handlers and streams for use with all the other filesystem functions (such as `fopen`, `fread` etc.).

# Parameters

`protocol`  
The wrapper name to be registered. Valid protocol names must contain alphanumerics, dots (.), plusses (+), or hyphens (-) only.

`class`  
The classname which implements the `protocol`.

`flags`  
Should be set to `STREAM_IS_URL` if `protocol` is a URL protocol. Default is 0, local stream.

# Return Values

`stream_wrapper_register` will return `false` if the `protocol` already has a handler.

# Examples

<div class="example">

<div class="title">

How to register a stream wrapper

</div>

```
<?php
$existed = in_array("var", stream_get_wrappers());
if ($existed) {
    stream_wrapper_unregister("var");
}
stream_wrapper_register("var", "VariableStream");
$myvar = "";

$fp = fopen("var://myvar", "r+");

fwrite($fp, "line1\n");
fwrite($fp, "line2\n");
fwrite($fp, "line3\n");

rewind($fp);
while (!feof($fp)) {
    echo fgets($fp);
}
fclose($fp);
var_dump($myvar);

if ($existed) {
    stream_wrapper_restore("var");
}

?>

    
```

    line1
    line2
    line3
    string(18) "line1
    line2
    line3
    "

        

</div>

# See Also

The [???](#class.streamwrapper) prototype class, [???](#stream.streamwrapper.example-1), `stream_wrapper_unregister`, `stream_wrapper_restore`, `stream_get_wrappers`
